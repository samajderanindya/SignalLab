from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="", case_sensitive=False, extra="ignore")

    orbit_env: str = "development"
    orbit_service_name: str = "orbit-api"
    orbit_api_prefix: str = "/api/v1"
    orbit_execution_mode: Literal["paper"] = "paper"
    orbit_log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()
