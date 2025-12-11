# app/schemas/booking.py

from datetime import date
from pydantic import BaseModel


class BookingBase(BaseModel):
    room_id: int
    check_in: date
    check_out: date


class BookingCreate(BookingBase):
    pass


class BookingRead(BookingBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True
