import sqlalchemy
import os
import asyncpg
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from typing import AsyncGenerator
from database.base import Base
import sqlite3

DATABASE_URL = "postgresql + asyncpg://username: password @ server:5432 / dbname"
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
SEE_DATABASE_URL = os.getenv("TEST_DATABASE_URL", "sqlite+aiosqlite:///:memory:")

#engine = create_async_engine(url=DATABASE_URL, echo=True)
engine = create_async_engine(url=TEST_DATABASE_URL, echo=True)


session_maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with session_maker() as session:
        yield session


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)