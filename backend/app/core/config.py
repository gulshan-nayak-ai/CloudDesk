from functools import lru_cache
from typing import Any

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        enable_decoding=False,
    )

    demo_mode: bool = True
    environment: str = "development"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    jwt_secret: str = "clouddesk-demo-secret"
    supabase_jwt_secret: str | None = None

    database_url: str = "sqlite+aiosqlite:///./data/support.db"
    checkpoint_db_path: str = "./data/checkpoints.db"

    redis_url: str = ""
    use_fake_redis: bool = False

    llm_provider: str = "fake"
    llm_api_key: str | None = None
    llm_model: str = "fake"

    embedding_provider: str = "fake"
    embedding_model: str = "fake"
    embedding_dimensions: int = 384

    vector_store: str = "memory"
    qdrant_url: str = "http://localhost:6333"
    qdrant_api_key: str | None = None
    qdrant_collection: str = "clouddesk_knowledge"

    approval_required_for_refunds: bool = True
    max_refund_without_approval: float = 0
    tool_timeout_seconds: float = 30
    rate_limit_per_minute: int = 120
    sample_data_dir: str = "./sample_data"

    langchain_tracing_v2: bool = False
    langchain_api_key: str | None = None
    langchain_project: str = "clouddesk-support"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> Any:
        if isinstance(value, str):
            value = value.strip()
            if not value:
                return []
            if value.startswith("["):
                return value
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    @property
    def effective_jwt_secret(self) -> str:
        return self.supabase_jwt_secret or self.jwt_secret


@lru_cache
def get_settings() -> Settings:
    return Settings()
