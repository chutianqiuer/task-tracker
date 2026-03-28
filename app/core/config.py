from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./task.db"  # 先用 SQLite，后面改 postgres

    class Config:
        env_file = ".env"

settings = Settings()