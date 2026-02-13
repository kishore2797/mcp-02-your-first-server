#!/usr/bin/env python3
"""
MCP Tutorial 02 — Your First MCP Server
Minimal FastMCP server with one tool. Run with stdio.
  python server.py --stdio
"""
from __future__ import annotations

import argparse
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My First Server", json_response=True)


@mcp.tool()
def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}! This is your first MCP server."


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdio", action="store_true", help="Use stdio transport")
    args = parser.parse_args()
    transport = "stdio" if args.stdio else "streamable-http"
    mcp.run(transport=transport)
