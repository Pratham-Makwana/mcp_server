import jwt
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timedelta


JWT_SECRET = "6aa25344-e1e2-40b5-b160-347d4f6935f6"
JWT_ALGORITHM = "HS256"
JWT_ISSUER = "http://localhost:8001"
JWT_EXPIRE_HOURS = 1
JWT_AUDIENCE = "my-mcp-server"


app = FastAPI(
    title="JWT Token Generator"
)

class TokenRequest(BaseModel):
    user_id : str
    email : str 
    password : str

class TokenResponse(BaseModel):
    access_token : str
    expires_in : int


@app.post("/token", response_model=TokenResponse)
def generate_token(req:TokenRequest) :
   now = datetime.now()
   exp = now + timedelta(hours=JWT_EXPIRE_HOURS)

   payload = {
       "sub": req.user_id,
       "email": req.email,
       "iat" : now,
       "exp" : exp,
       "iss": JWT_ISSUER,
       "aud": JWT_AUDIENCE
   }

   token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
   return TokenResponse(access_token=token, expires_in=JWT_EXPIRE_HOURS)


@app.get("/health")
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)