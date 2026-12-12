from pydantic import BaseModel, EmailStr, Field

from app.modules.users.schema import UserResponse

class RegisterUserRequest(BaseModel):
  full_name: str = Field(..., min_length=3, max_length=100, description="Full name of the user")
  email: EmailStr = Field(..., description="Email address of the user")
  password: str = Field(..., min_length=6, max_length=255, description="Password of the user")

class LoginUserRequest(BaseModel):
  email: EmailStr = Field(..., description="Email address of the user")
  password: str = Field(..., min_length=6, max_length=255, description="Password of the user")

class AuthResponse(BaseModel):
  access_token: str
  user: UserResponse