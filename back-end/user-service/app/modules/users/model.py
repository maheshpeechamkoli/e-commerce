from app.database.base import Base

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class Users(Base):
  __tablename__ = "users"

  full_name: Mapped[str]=mapped_column(String(100), nullable=False)
  email: Mapped[str]=mapped_column(String(100), nullable=False, unique=True)
  password_hash: Mapped[str]=mapped_column(String(255), nullable=False)
  role: Mapped[str]=mapped_column(String(50), nullable=False, default="customer")
  