from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Tells pydantic-settings to also read values from the .env file.
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str


settings = Settings()
