from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application configuration.

    Values are loaded from environment variables or .env file.
    Default values are used only when the variable is missing.
    """

    # Application
    APP_NAME: str = "Ask My Document"
    APP_DESCRIPTION: str = "LangChain-powered document question-answering API"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "local"
    DEBUG: bool = True

    # Server
    APP_HOST: str = "127.0.0.1"
    APP_PORT: int = 8000

    # LLM - required later
    GROQ_API_KEY: str | None = None
    GROQ_MODEL: str = "llama-3.1-8b-instant"

    UPLOAD_DIR: str = "storage/uploads"

    VECTOR_STORE_DIR: str = "storage/vector_store"
    EMBEDDING_MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
