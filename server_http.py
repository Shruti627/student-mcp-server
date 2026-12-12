
import os

from server import mcp

if __name__ == "__main__":

    # Configure HTTP server settings for MCP SDK 1.x
    mcp.settings.host = "127.0.0.1"
    mcp.settings.port = int(os.environ.get("PORT", 8000))

    # Start MCP using Streamable HTTP
    mcp.run(transport="streamable-http")
