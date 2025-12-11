from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Hotel Booking API"
    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str = "postgresql://hotel_user:hotel_pass@db:5432/hotel_db"

    JWT_SECRET_KEY: str = "supersecret"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
