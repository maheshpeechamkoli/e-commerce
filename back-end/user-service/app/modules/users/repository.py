from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.modules.users.model import Users
from fastapi_pagination.ext.sqlalchemy import apaginate
from fastapi_pagination import Page

class UserRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def create_user(self, user: Users) -> Users:
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def get_all_users(self, exclude_id: UUID) -> Page[Users]:
        statement = (
            select(Users)
            .where(Users.id != exclude_id)
            .order_by(Users.created_at.desc(), Users.id)
        )
        return await apaginate(self.db, statement)

    async def get_user_by_email(self, email: str) -> Users | None:
        statement = select(Users).where(Users.email == email)
        result = await self.db.scalars(statement)
        return result.first()

    async def get_user_by_id(self, user_id: UUID) -> Users | None:
        statement = select(Users).where(Users.id == user_id)
        result = await self.db.scalars(statement)
        return result.first()

    async def update_user(self, user: Users) -> Users:
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete_user(self, user: Users) -> None:
        await self.db.delete(user)
        await self.db.commit()
