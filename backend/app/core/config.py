"""App settings, read from environment variables or backend/.env (never from code)."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Tells pydantic-settings to also read values from the .env file.
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str


# Created once, at import: the app fails fast at startup if DATABASE_URL is missing.
settings = Settings()
