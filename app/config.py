from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Code Review Agent"
    app_version: str = "0.1.0"
    environment: str = "development"

    foundry_base_url: str = ""
    foundry_api_key: SecretStr = SecretStr("")
    claude_deployment_name: str = "claude-code-review"

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


settings = Settings()
