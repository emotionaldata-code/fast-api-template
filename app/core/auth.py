from typing import Optional
from fastapi import Request, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
import jwt

from app.config.settings import get_settings
from app.config.singletons import app_manager
from app.crud.user import get_user_by_email
from app.models.user import User

settings = get_settings()
COOKIE_NAME = f"token-{get_settings().APP_NAME}"

async def get_current_user(request: Request, db: AsyncSession = Depends(app_manager.get_db)) -> User:
    token_header = request.cookies.get(COOKIE_NAME)
    
    if token_header and token_header.startswith('"') and token_header.endswith('"'):
        token_header = token_header[1:-1]
    
    if not token_header:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )
        
    try:
        scheme, _, token = token_header.partition(" ")
        if not token: 
             if scheme.lower() != "bearer":
                 token = scheme # Fallback or error? Login sets "Bearer ", so we expect it.
             else:
                  # If scheme is Bearer but no token part?
                  pass
        
        if not token and scheme.lower() != "bearer":
             token = scheme
        elif not token:
             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token format")

        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")
            
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
        
    user = await get_user_by_email(db, email=email)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        
    return user
