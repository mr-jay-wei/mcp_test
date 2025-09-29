
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("add_tool_streamable", port=8002, host="0.0.0.0")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
