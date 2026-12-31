from fastmcp import FastMCP

mcp = FastMCP(name="basic_mcp")

def add_numbers(a : int, b:int) -> int:
    """
    Add two numbers and return the result.
    """
    return a + b,


### transport 
mcp.run(transport='streamable-http')