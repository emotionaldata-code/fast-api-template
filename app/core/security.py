from datetime import datetime, timedelta, timezone
from typing import Optional
import jwt
import hashlib
import bcrypt
from app.config.settings import get_settings

settings = get_settings()

def get_password_hash(password: str) -> str:
    hashed_input = hashlib.sha256(password.encode()).hexdigest()
    return bcrypt.hashpw(hashed_input.encode(), bcrypt.gensalt()).decode()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    hashed_input = hashlib.sha256(plain_password.encode()).hexdigest()
    return bcrypt.checkpw(hashed_input.encode(), hashed_password.encode())

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
