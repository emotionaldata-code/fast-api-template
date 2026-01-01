from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import text


class Base(DeclarativeBase):
    pass


class DatabaseManager:
    def __init__(self, db_url: str):
        self.engine = None
        self.session_maker = None
        self.db_url = db_url

    async def init(self):
        self.engine = create_async_engine(self.db_url, echo=True, pool_pre_ping=True)

        self.session_maker = async_sessionmaker(
            bind=self.engine, expire_on_commit=False, class_=AsyncSession
        )

    async def get_db(self):
        async with self.session_maker() as session:
            yield session

    async def close(self):
        if self.engine:
            await self.engine.dispose()

    async def print_schema(self):
        # Because get_db yields, we use 'async for' or 'async with'
        # if it were a context manager. Since it's a generator:
        async for session in self.get_db():
            # We use text() to execute raw SQL in SQLAlchemy 2.0
            query = text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)

            result = await session.execute(query)
            tables = result.scalars().all()

            print("--- Database Schema (Public Tables) ---")
            for table in tables:
                print(f"Table: {table}")
            print("---------------------------------------")
