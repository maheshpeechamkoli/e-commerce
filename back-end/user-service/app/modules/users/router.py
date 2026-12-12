from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import CurrentUser, get_current_user, require_admin
from app.database.session import get_db
from app.modules.users.schema import UserResponse, UpdateUser, AdminUpdateUser
from app.modules.users.service import UserService
from fastapi_pagination import Page

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("", response_model=Page[UserResponse])
async def get_all_users(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    return await UserService(db).get_all_users(current_user.id)


@router.get("/me", response_model=UserResponse)
async def get_me(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await UserService(db).get_user_by_id(current_user.id)


@router.put("/me", response_model=UserResponse)
async def update_me(
    data: UpdateUser,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await UserService(db).update_user(current_user.id, data)


@router.get("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_admin)])
async def get_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    return await UserService(db).get_user_by_id(user_id)


@router.put("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_admin)])
async def update_user(user_id: UUID, data: AdminUpdateUser, db: AsyncSession = Depends(get_db)):
    return await UserService(db).update_user(user_id, data)


@router.delete("/{user_id}", response_model=dict, dependencies=[Depends(require_admin)])
async def delete_user(user_id: UUID, db: AsyncSession = Depends(get_db)):
    return await UserService(db).delete_user(user_id)
