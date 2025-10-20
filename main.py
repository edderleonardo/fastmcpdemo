from fastmcp import FastMCP

mcp = FastMCP("DemoMCPServer")


@mcp.tool
def greet(name: str) -> str:
    """Greets a person with the given name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
