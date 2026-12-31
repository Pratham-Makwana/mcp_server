JWT_SECRET = "6aa25344-e1e2-40b5-b160-347d4f6935f6"
JWT_ALGORITHM = "HS256"
JWT_ISSUER = "http://localhost:8001"
JWT_EXPIRE_HOURS = 1
JWT_AUDIENCE = "my-mcp-server"


from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import JWTVerifier
from fastmcp.server.dependencies import get_access_token

verifier = JWTVerifier(
    public_key=JWT_SECRET,
    algorithm=JWT_ALGORITHM,
    issuer=JWT_ISSUER,
    audience=JWT_AUDIENCE
)


mcp = FastMCP(name="Secure MCP Server", auth=verifier)


@mcp.tool
def whoami() -> dict:
    "Returns the current user information"
    token = get_access_token()
    print("\n\n", token, "\n\n")
    return {
        "client_id":token.client_id,
        "email": token.claims.get("email", ""),
    }

mcp.run(transport='streamable-http')