from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
from fastapi import HTTPException, status

SECRET_KEY = "change-this"
ALGO = "HS256"
EXPIRE_MIN = 60

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pw(pw: str) -> str:
    return pwd.hash(pw)

def verify_pw(raw: str, hashed: str) -> bool:
    return pwd.verify(raw, hashed)

def create_token(user_id: int):
    exp = datetime.utcnow() + timedelta(minutes=EXPIRE_MIN)
    payload = {"sub": str(user_id), "exp": exp}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGO)

def decode_token(token: str) -> int:
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGO])
        return int(data.get("sub"))
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
