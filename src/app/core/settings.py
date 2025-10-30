from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Todo App"
    DATABASE_URL: str = "sqlite:///./todo.db"
    API_VER_STR: str = "/api/v1"
    BACKEND_CORS_ORIGINS: str = "*"
    LOGGING_CONF: str = "logging.json"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
