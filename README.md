# Hotel Booking Backend

Учебный backend-сервис для системы онлайн-бронирования номеров в отеле.

## Стек

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker, docker-compose

## Структура

- `app/core` — настройки и безопасность (конфиг, JWT-утилиты, хэширование пароля)
- `app/db` — база данных (SessionLocal, Base)
- `app/models` — модели SQLAlchemy (`User`, `Room`, `Booking`)
- `app/schemas` — Pydantic-схемы для запросов/ответов
- `app/api/v1` — роуты API (auth, rooms, bookings, health)
- `Dockerfile` — образ backend-сервиса
- `docker-compose.yml` — запуск backend + PostgreSQL

## Запуск

### 1. Клонировать репозиторий

```bash
git clone <URL_ТВОЕГО_РЕПОЗИТОРИЯ>
cd hotel-booking-backend
