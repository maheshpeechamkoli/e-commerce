from enum import Enum
from uuid import UUID

from pydantic import BaseModel

class UserRole(str, Enum):
    ADMIN = "admin"
    CUSTOMER = "customer"

class UserBase(BaseModel):
    full_name: str
    email: str

class UserResponse(UserBase):
    id: UUID
    is_active: bool
    role: UserRole

    class Config:
        from_attributes = True

class UpdateUser(BaseModel):
    full_name: str | None = None

class AdminUpdateUser(UpdateUser):        # PUT /users/{user_id}
    role: UserRole | None = None
    is_active: bool | None = None