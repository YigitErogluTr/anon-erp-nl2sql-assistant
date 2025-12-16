from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    PROVIDER: str = os.getenv("PROVIDER", "openai").lower()
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")

    DB_DIALECT: str = os.getenv("DB_DIALECT", "mssql").lower()
    DB_DSN: str = os.getenv("DB_DSN", "")
    DB_HOST: str = os.getenv("DB_HOST", "")
    DB_PORT: str = os.getenv("DB_PORT", "")
    DB_USER: str = os.getenv("DB_USER", "")
    DB_PASS: str = os.getenv("DB_PASS", "")
    DB_NAME: str = os.getenv("DB_NAME", "")

    SQL_MAX_ROWS: int = int(os.getenv("SQL_MAX_ROWS", "200"))
    FORCE_LIMIT: bool = os.getenv("FORCE_LIMIT", "true").lower() == "true"

    LOG_DIR: str = os.getenv("LOG_DIR", "logs")

settings = Settings()
