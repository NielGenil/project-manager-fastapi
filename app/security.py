from datetime import datetime, timezone, timedelta
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from .config import setting
from .database import get_db
from . import models

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)

def create_access_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=setting.access_token_expire_minutes)
    return jwt.encode({"sub": str(user_id), "exp": expire}, setting.secret_key, algorithm=setting.algorithm)

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> models.User:
    error = HTTPException(401, "Invalid or Expired Token")
    try:
        payload = jwt.decode(token, setting.secret_key, algorithms=[setting.algorithm])
        user_id = int(payload["sub"])
    except (jwt.PyJWKError, KeyError, ValueError):
        raise error
    user = db.get(models.User, user_id)
    if not user:
        raise error
    return user

def required_role(*roles: str):
    def checker(user: models.User = Depends(get_current_user)):
        allowed_roles = [role.lower() for role in roles]
        if user.role.lower() not in allowed_roles:
            raise HTTPException(403, "Not allowed")
        return user
    return checker