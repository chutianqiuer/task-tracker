from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./task.db"  # 默认本地测试，.env 可覆盖成 Postgres

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()