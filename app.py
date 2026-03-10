from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("server",port=8000)


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


@mcp.tool()
def sub(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b


if __name__ == "__main__":
    # Run MCP server using Streamable HTTP
    mcp.run(transport="streamable-http")