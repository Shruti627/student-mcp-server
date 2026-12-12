
import os
import hmac

import uvicorn
from dotenv import load_dotenv

from server import mcp
from mcp.server.transport_security import TransportSecuritySettings


load_dotenv()

API_KEY = os.getenv("MCP_API_KEY")

if not API_KEY:
    raise RuntimeError("MCP_API_KEY is missing. Check your .env file.")


class APIKeyMiddleware:

    def __init__(self, app, api_key):
        self.app = app
        self.api_key = api_key

    async def __call__(self, scope, receive, send):

        if scope["type"] != "http" or scope["path"] != "/mcp":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        authorization = headers.get(b"authorization", b"").decode(
            "utf-8", errors="ignore"
        )

        expected = f"Bearer {self.api_key}"

        if not hmac.compare_digest(authorization, expected):

            body = b'{"error":"Unauthorized. Invalid or missing API key."}'

            await send({
                "type": "http.response.start",
                "status": 401,
                "headers": [
                    (b"content-type", b"application/json"),
                    (b"content-length", str(len(body)).encode()),
                ],
            })

            await send({
                "type": "http.response.body",
                "body": body,
            })

            return

        await self.app(scope, receive, send)


if __name__ == "__main__":

    render_hostname = os.environ.get("RENDER_EXTERNAL_HOSTNAME")

    if render_hostname:
        mcp.settings.host = "0.0.0.0"
        mcp.settings.transport_security = TransportSecuritySettings(
            allowed_hosts=[
                render_hostname,
                f"{render_hostname}:*"
            ],
            allowed_origins=[
                f"https://{render_hostname}"
            ]
        )
    else:
        mcp.settings.host = "127.0.0.1"

    app = APIKeyMiddleware(
        mcp.streamable_http_app(),
        API_KEY
    )

    port = int(os.environ.get("PORT", 8000))

    uvicorn.run(
        app,
        host=mcp.settings.host,
        port=port
    )
