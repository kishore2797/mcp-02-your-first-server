# 🚀 MCP Tutorial 02 — Your First MCP Server

<p align="center">
  <a href="https://github.com/kishore2797/mastering-mcp"><img src="https://img.shields.io/badge/Series-Mastering_MCP-blue?style=for-the-badge" /></a>
  <img src="https://img.shields.io/badge/Part-2_of_8-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Difficulty-Beginner-brightgreen?style=for-the-badge" />
</p>

> **Part of the [Mastering MCP](https://github.com/kishore2797/mastering-mcp) tutorial series**  
> Previous: [01 — What Is MCP?](https://github.com/kishore2797/mcp-01-what-is-mcp) | Next: [03 — Tools](https://github.com/kishore2797/mcp-03-tools)

---

## 🌍 Real-World Scenario

> You want Cursor or Claude to call your internal “lookup doc” API. The fastest path is a tiny MCP server with one tool that wraps that API. This tutorial gets you to a **running server with one tool** in under five minutes.

---

## 🏗️ What You'll Build

A minimal FastMCP server that exposes a single **tool** (e.g. `greet`) and runs over **stdio**. You'll run it and test it with the MCP Inspector or the example client.

```
Your machine
  ┌─────────────────┐     stdio      ┌─────────────────┐
  │  MCP Inspector   │ ◄────────────► │  server.py      │
  │  or client       │                │  (FastMCP)      │
  └─────────────────┘                └─────────────────┘
```

## 🔑 Key Concepts

- **FastMCP** — High-level server class from the MCP Python SDK.
- **@mcp.tool()** — Decorator to expose a function as a tool (name, description, args from signature).
- **stdio transport** — Server runs as a subprocess; client talks over stdin/stdout.
- **Initialization** — Client and server exchange capabilities at startup.

## 🛠 Tech Stack

| Layer | Technology |
|-------|------------|
| Language | Python 3.10+ |
| SDK | Official MCP Python SDK (`mcp`) |
| Server | FastMCP |

## 📁 Project Structure

```
mcp-02-your-first-server/
├── example/
│   ├── server.py         # Minimal FastMCP server, one tool
│   ├── requirements.txt
│   └── README (in repo)
└── README.md
```

## 🚀 Quick Start

```bash
cd example
pip install -r requirements.txt
python server.py --stdio
```

Then in another terminal, run the MCP Inspector and connect via stdio (command: `python`, args: `server.py --stdio` from the example dir), or run a small client that spawns this server.

## 📦 Example

A minimal server with one tool:

```bash
cd example
pip install -r requirements.txt
python server.py --stdio
```

Use [MCP Inspector](https://github.com/modelcontextprotocol/inspector) (stdio mode) and set command to `python` and args to `server.py --stdio` (with cwd = example directory). You should see the `greet` tool and be able to call it.

## 📖 What You'll Learn

1. How to create a FastMCP server and expose one tool
2. How to run the server with stdio
3. How to discover and call the tool (Inspector or client)

## 📋 Prerequisites

- Python 3.10+
- Concepts from Tutorial 01 (what MCP is)

## 🔗 Next Step

Go to [mcp-03-tools](https://github.com/kishore2797/mcp-03-tools) to add multiple tools and richer schemas.
