# app/api/v1/bookings.py

from datetime import date
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.booking import Booking
from app.models.room import Room
from app.schemas.booking import BookingCreate, BookingRead

router = APIRouter(tags=["bookings"])


# временная заглушка вместо JWT-аутентификации
TEST_USER_ID = 1


@router.post("/bookings", response_model=BookingRead, summary="Create Booking")
def create_booking(
    payload: BookingCreate,
    db: Session = Depends(get_db),
):
    """
    Создать бронирование.
    Валидация:
    - check_in <= check_out
    - комната существует
    """

    # 1. Проверка дат
    if payload.check_in > payload.check_out:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="check_in must be before or equal to check_out",
        )

    # 2. Проверка, существует ли комната
    room = db.query(Room).filter(Room.id == payload.room_id).first()
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found",
        )

    # 3. Создание бронирования
    booking = Booking(
        user_id=TEST_USER_ID,
        room_id=payload.room_id,
        check_in=payload.check_in,
        check_out=payload.check_out,
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return booking


@router.get(
    "/bookings/my",
    response_model=List[BookingRead],
    summary="List My Bookings"
)
def list_my_bookings(
    db: Session = Depends(get_db),
):
    """
    Получить список всех бронирований тестового пользователя
    """

    bookings = (
        db.query(Booking)
        .filter(Booking.user_id == TEST_USER_ID)
        .order_by(Booking.check_in)
        .all()
    )

    return bookings
