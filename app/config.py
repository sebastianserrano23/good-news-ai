from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings, loaded from environment variables and the .env file.

    Field names map to env vars case-insensitively (database_url <- DATABASE_URL).
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str  # required: the app won't start without it
    redis_url: str = "redis://localhost:6379/0"
    fetch_interval_minutes: int = 15


settings = Settings()  # type: ignore
