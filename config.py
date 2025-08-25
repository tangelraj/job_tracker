import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    # Production: set DATABASE_URL in .env (postgres). Fallback to SQLite for quick dev.
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///job_applications.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
