import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "secret")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret")
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
    MONGO_USER = os.getenv("MONGO_USER", "admin")
    MONGO_PASSWORD = os.getenv("MONGO_PASSWORD", "secretpassword")
    MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "mongodb-instance")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-api-key")
