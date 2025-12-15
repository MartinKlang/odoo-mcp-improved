#!/usr/bin/env python
from fastmcp import FastMCP
from odoo_mcp.server import mcp  # FastMCP instance from our code

if __name__ == "__main__":
    # mcp.settings.host = "0.0.0.0"
    # mcp.settings.port = 8000
    mcp.run()
