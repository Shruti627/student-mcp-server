# 🎓 Student Management MCP Server [![M8ven Score](https://m8ven.ai/badge/mcp/shruti627-student-mcp-server-zqu8ex?v=3a8cdad29640db8c75c2116c0eaadc5d)](https://m8ven.ai/mcp/shruti627-student-mcp-server-zqu8ex?s=readme)

A Python-based **Model Context Protocol (MCP) Server** that lets AI
assistants interact with student records through natural language.

Built with **FastMCP, SQLite, FastAPI, and Streamable HTTP**, this
project demonstrates how an AI application can connect to an external
database through a standard tool-based interface.

------------------------------------------------------------------------


## ✨ Features

-   🧰 **Seven MCP tools** for managing student records.
-   ➕ Create new student records.
-   📖 Read and search student information.
-   ✏️ Update existing student details.
-   🗑️ Delete student records.
-   🗄️ SQLite database integration.
-   🔌 STDIO transport support.
-   🌐 Streamable HTTP transport support.
-   🧪 Test using MCP Inspector.
-   ⚡ FastAPI REST API integration.
-   🤖 Compatible with MCP-compatible clients such as Claude.

------------------------------------------------------------------------

## 🛠️ Tech Stack

  -----------------------------------------------------------------------
  Technology                          Purpose
  ----------------------------------- -----------------------------------
  🐍 Python                           Main programming language

  🔗 Model Context Protocol (MCP)     Standard interface for connecting
                                      AI assistants to tools

  ⚡ FastMCP                          Simplifies MCP server and tool
                                      creation

  🗄️ SQLite                           Stores student records

  🚀 FastAPI                          Provides REST API integration

  🌐 Uvicorn                          Runs the FastAPI application and
                                      HTTP server
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 🧰 Available MCP Tools

  MCP Tool                      Description
  ----------------------------- ------------------------------------------
  `get_all_students`            📋 Retrieves all student records
  `get_student_by_id`           🔎 Finds a student using their ID
  `get_student_by_name`         🔍 Searches for students by name
  `add_student`                 ➕ Adds a new student record
  `update_student`              ✏️ Updates an existing student's details
  `delete_student`              🗑️ Deletes a student record
  `debug_database_connection`   🩺 Checks database connectivity

------------------------------------------------------------------------

## 📁 Project Structure

``` text
student-mcp-server/
│
├── api.py                 # FastAPI REST API
├── database.py            # SQLite database operations
├── requirements.txt       # Python dependencies
├── server.py              # MCP server using STDIO transport
├── server_http.py         # MCP server using Streamable HTTP
├── test_database.py       # Database tests
└── README.md              # Project documentation
```

------------------------------------------------------------------------

## 🚀 Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/Shruti627/student-mcp-server.git
cd student-mcp-server
```

### 2. Create a virtual environment

``` bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

``` bash
venv\Scripts\activate
```

**macOS / Linux:**

``` bash
source venv/bin/activate
```

### 4. Install dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## ▶️ Running the Project

### Option 1: STDIO Transport

Start the MCP server:

``` bash
python server.py
```

STDIO is commonly used when an MCP client launches the server as a local
process and communicates with it through standard input and output.

### Option 2: Streamable HTTP Transport

Start the HTTP MCP server:

``` bash
python server_http.py
```

The MCP endpoint is:

``` text
http://127.0.0.1:8000/mcp
```

Streamable HTTP allows an MCP client to connect to the server over HTTP.

> **Note:** Keep the server terminal running while connecting your MCP
> client. If port `8000` is already in use, stop the other process or
> configure a different available port.

------------------------------------------------------------------------

## 🧪 Testing with MCP Inspector

MCP Inspector provides an interface to connect to the server and test
its tools.

### 1. Start MCP Inspector

Open a separate terminal and run:

``` bash
npx -y @modelcontextprotocol/inspector
```

### 2. Connect to the HTTP server

-   Select **Streamable HTTP** as the transport.
-   Enter the MCP endpoint:

``` text
http://127.0.0.1:8000/mcp
```

-   Click **Connect**.
-   Open the **Tools** section to view and test the available MCP tools.

You can also connect the STDIO server to compatible MCP clients such as
Claude by configuring the client to launch `server.py`.

------------------------------------------------------------------------

## 🧠 How It Works

``` text
       User asks a question
                |
                v
         AI Assistant
                |
                v
           MCP Client
                |
                v
          MCP Server
                |
                v
        Registered MCP Tool
                |
                v
        Database Functions
                |
                v
          SQLite Database
                |
                v
       Result returned to AI
                |
                v
        Response to the user
```

1.  The user asks the AI assistant to perform an operation on student
    records.
2.  The MCP client communicates with the MCP server.
3.  The server exposes registered tools that the assistant can call.
4.  The selected tool invokes the corresponding database function.
5.  SQLite performs the requested operation.
6.  The result is returned through the MCP server to the assistant.

------------------------------------------------------------------------

## 🎯 Learning Objectives

This project demonstrates:

-   🏗️ Understanding MCP client-server architecture.
-   🧰 Creating and registering MCP tools with FastMCP.
-   🔄 Performing CRUD operations through MCP tools.
-   🗄️ Connecting an MCP server to an SQLite database.
-   🔌 Understanding STDIO and Streamable HTTP transports.
-   🧪 Testing MCP tools with MCP Inspector.
-   🌐 Integrating MCP functionality with a FastAPI application.
-   🤖 Enabling AI assistants to interact with external systems.

------------------------------------------------------------------------

## 🔮 Possible Future Enhancements

-   🔐 Add authentication and role-based access control.
-   ✅ Add stronger input validation and error handling.
-   📊 Build a web dashboard for student management.
-   🧾 Add pagination and filtering for large student datasets.
-   🐳 Containerize the application using Docker.
-   ☁️ Deploy the HTTP server to a cloud platform.

------------------------------------------------------------------------

## 👩‍💻 Author

**Shruti Sangvikar**

-   🐙 GitHub: [@Shruti627](https://github.com/Shruti627)

------------------------------------------------------------------------

⭐ If you find this project useful, consider giving the repository a
star!
