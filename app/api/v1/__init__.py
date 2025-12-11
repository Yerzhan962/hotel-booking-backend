# app/api/v1/__init__.py
from fastapi import APIRouter

from app.api.v1 import auth
from app.api.v1 import rooms
from app.api.v1 import bookings

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(rooms.router, tags=["rooms"])
api_router.include_router(bookings.router, tags=["bookings"])
