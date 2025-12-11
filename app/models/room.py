from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship

from app.db.session import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    number = Column(String, unique=True, nullable=False)
    room_type = Column(String, nullable=False)
    price_per_night = Column(Float, nullable=False)

    bookings = relationship("Booking", back_populates="room")
    reviews = relationship("Review", back_populates="room")
