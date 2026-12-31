from dotenv import load_dotenv
load_dotenv()
import os 

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_ID")
MCP_SERVER_URL =  os.getenv("MCP_SERVER_URL")


from fastmcp.server.auth.providers.google import GoogleProvider
from fastmcp import FastMCP
from fastmcp.server.dependencies import get_access_token

verifier = GoogleProvider(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    base_url=MCP_SERVER_URL
)

mcp = FastMCP(name="Secure Google MCP Server", auth=verifier)


@mcp.tool
def whoami() -> dict:
    "Returns the current user information"
    token = get_access_token()
    print("\n\n", token, "\n\n")
    return {
        "client_id":token.client_id,
    }

mcp.run(transport='streamable-http')

