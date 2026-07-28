from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings"""
    app_name: str = "Beon Tech Interview"
    model_config = SettingsConfigDict(env_file=".env")
    model: str
    temperature: float
    google_api_key: SecretStr



# @lru_cache
# def get_settings():
#     return Settings()
