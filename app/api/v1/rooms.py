# app/api/v1/rooms.py
from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.room import Room as RoomModel
from app.schemas.room import Room, RoomCreate

router = APIRouter()


@router.get("/rooms", response_model=List[Room])
def list_rooms(db: Session = Depends(get_db)):
    rooms = db.query(RoomModel).all()
    return rooms


@router.post("/rooms", response_model=Room, status_code=201)
def create_room(payload: RoomCreate, db: Session = Depends(get_db)):
    room = RoomModel(
        number=payload.number,
        capacity=payload.capacity,
        price_per_night=payload.price_per_night,
    )
    db.add(room)
    db.commit()
    db.refresh(room)
    return room
