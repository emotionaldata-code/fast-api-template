from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "FastAPI-Template"
    SECRET: str
    DATABASE_URL: str
    SECRET_KEY: str = "supersecret"
    ALGORITHM: str = "HS256"
    ENVIRONMENT: str = "development"

    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="allow",
        arbitrary_types_allowed=True,
    )


@lru_cache
def get_settings():
    return Settings()
