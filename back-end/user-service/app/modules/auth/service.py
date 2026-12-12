from fastapi import HTTPException
from fastapi.concurrency import run_in_threadpool
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from app.core.security import create_access_token, hash_password, verify_password
from app.modules.auth.schema import LoginUserRequest, RegisterUserRequest
from app.modules.users.model import Users
from app.modules.users.repository import UserRepository
from app.modules.users.schema import UserRole


class AuthService:
    def __init__(self, db: AsyncSession) -> None:
        self.user_repository = UserRepository(db)

    async def register_user(self, payload: RegisterUserRequest) -> dict:
        existing_user = await self.user_repository.get_user_by_email(payload.email)
        if existing_user is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists.")

        # Hashing is slow CPU work, so run it in a thread to avoid blocking other requests
        password_hash = await run_in_threadpool(hash_password, payload.password)

        new_user = Users(
            full_name=payload.full_name,
            email=payload.email,
            password_hash=password_hash,
            role=UserRole.CUSTOMER
        )
        db_user = await self.user_repository.create_user(new_user)

        access_token = create_access_token(str(db_user.id), db_user.role)
        return {
            "access_token": access_token,
            "user": db_user
        }

    async def login_user(self, payload: LoginUserRequest) -> dict:
        user = await self.user_repository.get_user_by_email(payload.email)
        if user is None or not await run_in_threadpool(verify_password, payload.password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")

        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Account is disabled.")

        return {
            "access_token": create_access_token(str(user.id), user.role),
            "user": user
        }