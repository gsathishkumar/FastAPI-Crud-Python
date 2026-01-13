from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
import os

APP_ENV = os.getenv("APP_ENV", "dev")

class DatabaseSettings(BaseModel):
    host: str
    port: int
    user: str
    password: str
    name: str

class Settings(BaseSettings):
    app_name: str
    app_port: int
    
    db: DatabaseSettings

    model_config = SettingsConfigDict(
        env_file=f".env.{APP_ENV}",
        env_file_encoding="utf-8",
        env_nested_delimiter="__"
    )

settings = Settings()