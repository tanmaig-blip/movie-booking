from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from backend.database import Base

class Movie(Base):
    __tablename__ = "movies"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)

class Screening(Base):
    __tablename__ = "screenings"
    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(Integer, ForeignKey("movies.id"))
    time = Column(String)

class Seat(Base):
    __tablename__ = "seats"
    id = Column(Integer, primary_key=True, index=True)
    screening_id = Column(Integer)
    seat_number = Column(String)
    is_booked = Column(Boolean, default=False)