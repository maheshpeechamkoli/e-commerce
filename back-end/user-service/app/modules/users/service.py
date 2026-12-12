from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.modules.users.repository import UserRepository
from app.modules.users.model import Users
from app.modules.users.schema import UpdateUser
from fastapi_pagination import Page

class UserService:
    def __init__(self, db: AsyncSession) -> None:
        self.user_repository = UserRepository(db)

    async def get_user_by_id(self, user_id: UUID) -> Users:
        user = await self.user_repository.get_user_by_id(user_id)
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
        return user

    async def get_all_users(self, current_user_id: UUID) -> Page[Users]:
        return await self.user_repository.get_all_users(current_user_id)

    async def update_user(self, user_id: UUID, user: UpdateUser):
        existing_user = await self.user_repository.get_user_by_id(user_id)
        if existing_user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="User not found."
            )

        changes = user.model_dump(exclude_unset=True, exclude_none=True)
        for field, value in changes.items():
            setattr(existing_user, field, value)

        updated_user = await self.user_repository.update_user(existing_user)
        return updated_user

    async def delete_user(self, user_id: UUID):
        existing_user = await self.user_repository.get_user_by_id(user_id)
        if existing_user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="User not found."
            )
        await self.user_repository.delete_user(existing_user)
        return {"detail": "User deleted successfully."}