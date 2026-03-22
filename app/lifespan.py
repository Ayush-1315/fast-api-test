from collections.abc import AsyncGenerator
from  contextlib import asynccontextmanager
from db.base import Base
from db.main import engine

@asynccontextmanager
async def life_span(app)->AsyncGenerator[None,None]:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)   
        yield
        await engine.dispose()
