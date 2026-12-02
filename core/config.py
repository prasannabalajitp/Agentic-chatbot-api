import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    NVIDIA_API_KEY=os.getenv("NVIDIA_API_KEY")
    MODEL_NAME=os.getenv("MODEL")
    EMBEDDING_MODEL=os.getenv("EMBEDDING_MODEL")
    HARNESS_MODEL=os.getenv("HARNESS_MODEL")
    PLANNER_MODEL = os.getenv("PLANNER_MODEL")
    TITLE_MODEL = os.getenv("TITLE_MODEL")
    BASE_URL = os.getenv("BASE_URL")

    MONGODB_URI = os.getenv("MONGODB_URI")
    DATABASE_NAME = os.getenv("DATABASE_NAME")
    CHECKPOINT_COLLECTION = os.getenv("CHECKPOINT_COLLECTION")
    CHECKPOINT_WRITES_COLLECTION=os.getenv("CHECKPOINT_WRITES_COLLECTION")

    GEO_URL=os.getenv("GEO_URL")
    WEATHER_URL=os.getenv("WEATHER_URL")

    AWS_REGION=os.getenv("AWS_REGION")
    S3_BUCKET_NAME=os.getenv("S3_BUCKET_NAME")

    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM")
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES"))
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_DAYS"))

settings = Settings()
