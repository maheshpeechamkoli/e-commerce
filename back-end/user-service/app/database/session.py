from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings

engine=create_async_engine(
    settings.DATABASE_URL, 
    pool_pre_ping=True, 
    pool_size=5, 
    max_overflow=10, 
    pool_recycle=3600
)

SessionLocal=async_sessionmaker(bind=engine, expire_on_commit=False)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as db:
        yield db