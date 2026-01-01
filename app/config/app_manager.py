from app.config.settings import Settings
from app.config.database import DatabaseManager


class AppManager:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.database_manager = DatabaseManager(settings.DATABASE_URL)

    async def init_app(self):
        await self.database_manager.init()

    async def get_db(self):
        async with self.database_manager.session_maker() as session:
            yield session

    async def close_app(self):
        await self.database_manager.close()
