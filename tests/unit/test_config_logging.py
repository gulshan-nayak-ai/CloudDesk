import json
import logging

from backend.app.core.config import Settings, get_settings
from backend.app.core.logging import setup_logging


def test_settings_defaults_to_offline_demo_mode(monkeypatch):
    monkeypatch.delenv("DEMO_MODE", raising=False)
    monkeypatch.delenv("LLM_PROVIDER", raising=False)

    settings = Settings()

    assert settings.demo_mode is True
    assert settings.llm_provider == "fake"


def test_settings_reads_environment_and_effective_jwt_secret(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    monkeypatch.setenv("CORS_ORIGINS", "https://one.example,http://two.example")
    monkeypatch.setenv("SUPABASE_JWT_SECRET", "supabase-secret")

    settings = Settings()

    assert settings.demo_mode is False
    assert settings.cors_origins == ["https://one.example", "http://two.example"]
    assert settings.effective_jwt_secret == "supabase-secret"


def test_get_settings_is_cached(monkeypatch):
    get_settings.cache_clear()
    monkeypatch.setenv("LLM_MODEL", "cached-model")

    assert get_settings().llm_model == "cached-model"
    assert get_settings() is get_settings()
    get_settings.cache_clear()


def test_setup_logging_emits_json_with_context(capsys):
    setup_logging("INFO")

    logging.getLogger("config-test").info(
        "configured",
        extra={"request_id": "request-123", "workflow_id": "workflow-456"},
    )

    payload = json.loads(capsys.readouterr().out)
    assert payload["level"] == "INFO"
    assert payload["message"] == "configured"
    assert payload["request_id"] == "request-123"
    assert payload["workflow_id"] == "workflow-456"
