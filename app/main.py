from fastapi import FastAPI

from app.api.v1 import api_router
from app.db.session import Base, engine
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
)

# Создаём таблицы при старте (для учебного проекта этого достаточно)
Base.metadata.create_all(bind=engine)


@app.get("/")
async def read_root():
    return {"message": "Hotel booking backend is running"}


@app.get("/health", tags=["service"])
async def health_check():
    return {"status": "ok"}


# Подключаем роуты v1
app.include_router(api_router, prefix=settings.API_V1_PREFIX)
