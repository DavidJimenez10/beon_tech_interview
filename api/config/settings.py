from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings"""
    app_name: str = "Beon Tech Interview"
    model_config = SettingsConfigDict(env_file=".env")



# @lru_cache
# def get_settings():
#     return Settings()
