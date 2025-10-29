import asyncio
import logging

from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# FastAPI ve SlowAPI yapılandırması
app = FastAPI()
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(429, _rate_limit_exceeded_handler)

# Sabit token ve IP whitelist
AUTH_TOKEN = "mysecrettoken123"
ALLOWED_IPS = {"192.168.1.10", "192.168.1.20", "127.0.0.1"}

# Token doğrulama
security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    if credentials.scheme != "Bearer" or credentials.credentials != AUTH_TOKEN:
        raise HTTPException(status_code=401, detail="Geçersiz veya eksik token")

# IP doğrulama
def verify_ip(request: Request):
    client_ip = request.client.host
    if client_ip not in ALLOWED_IPS:
        raise HTTPException(status_code=403, detail="IP adresiniz bu servise erişemez.")

# Kullanıcı modeli
class UserRequest(BaseModel):
    username: str

# Kullanıcı silme endpointi
@app.post("/delete-user", dependencies=[Depends(verify_ip), Depends(verify_token)])
@limiter.limit("5/minute")
async def delete_user(
    _request: Request,
    body: UserRequest,
):
    try:
        # args listesi güvenli; shlex kullanımı opsiyonel
        proc = await asyncio.create_subprocess_exec(
            "powershell.exe", "-ExecutionPolicy", "Bypass", "-File", r"C:\Scripts\delete_user.ps1", "-Username", body.username,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        stdout, stderr = await proc.communicate()
        out = stdout.decode().strip()
        err = stderr.decode().strip()

        if proc.returncode == 0:
            return {"message": out}
        else:
            raise HTTPException(status_code=500, detail=err or out or f"Exit {proc.returncode}")

    except Exception as e:
        logger.exception("Unhandled error in handler")  # tam traceback'i loglar
        raise HTTPException(status_code=500, detail="Internal server error") from e
