from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.modules.auth.schema import AuthResponse, LoginUserRequest, RegisterUserRequest
from app.modules.auth.service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterUserRequest, db: AsyncSession = Depends(get_db)):
    return await AuthService(db).register_user(payload)


@router.post("/login", response_model=AuthResponse)
async def login(payload: LoginUserRequest, db: AsyncSession = Depends(get_db)):
    return await AuthService(db).login_user(payload)