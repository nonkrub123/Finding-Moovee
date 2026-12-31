from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Read from the environment variables DATABASE_URL and REDIS_URL."""

    database_url: str
    redis_url: str


settings = Settings()
