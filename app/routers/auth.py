from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.ext.asyncio import AsyncSession
from app.config.singletons import app_manager
from app.schemas.user import UserCreate, UserResponse, Token, UserLogin
from app.crud.user import create_user, get_user_by_email
from app.core.security import create_access_token, verify_password
from app.config.settings import get_settings
from app.core.auth import get_current_user

COOKIE_NAME = f"token-{get_settings().APP_NAME}"

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/register", response_model=UserResponse)
async def register(user: UserCreate, db: AsyncSession = Depends(app_manager.get_db)):
    db_user = await get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return await create_user(db=db, user=user)

@auth_router.post("/login", response_model=Token)
async def login(response: Response, login_data: UserLogin, db: AsyncSession = Depends(app_manager.get_db)):
    user = await get_user_by_email(db, email=login_data.email)
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.email})
    
    settings = get_settings()
    response.set_cookie(
        key=COOKIE_NAME, 
        value=f"Bearer {access_token}", 
        httponly=True,
        max_age=3600,
        samesite="lax",
        secure=settings.ENVIRONMENT == "production"
    )
    
    return {"access_token": "Bearer", "token_type": COOKIE_NAME}

@auth_router.get("/me", response_model=UserResponse)
async def get_current_user_data(user: UserResponse = Depends(get_current_user)):
    return user

@auth_router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(key=COOKIE_NAME)
    return {"message": "Logged out successfully"}
