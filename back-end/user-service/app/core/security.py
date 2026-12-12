from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from fastapi import status, HTTPException
from app.core.config import settings
import jwt

password_hasher = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hasher.verify(password, hashed_password)

def create_access_token(subject: str, role: str) -> str:
    expires_delta = datetime.now(timezone.utc) + timedelta(minutes=30)
    data = {
        "sub": subject, 
        "role": role,
        "exp": expires_delta
        
      }
    return jwt.encode(data, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

def decode_access_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
