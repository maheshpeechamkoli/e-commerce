from dataclasses import dataclass
from uuid import UUID

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.security import decode_access_token
from app.modules.users.schema import UserRole

bearer = HTTPBearer()


@dataclass
class CurrentUser:
    id: UUID
    role: UserRole


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
) -> CurrentUser:
    payload = decode_access_token(credentials.credentials)
    return CurrentUser(id=UUID(payload["sub"]), role=UserRole(payload["role"]))


async def require_admin(current_user: CurrentUser = Depends(get_current_user)) -> CurrentUser:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required.")

    return current_user
