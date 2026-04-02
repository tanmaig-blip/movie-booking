from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from backend.database import SessionLocal, engine
from backend import models
import os

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="🎬 Movie Booking API")

from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:5173",   # React local
    "http://127.0.0.1:5173",
    "https://your-frontend.vercel.app"  # later when deployed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   # 🔥 DO NOT USE "*" with credentials
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "API Running 🚀"}

# Get Movies
@app.get("/movies")
def get_movies(db: Session = Depends(get_db)):
    return db.query(models.Movie).all()

# Get Screenings
@app.get("/screenings")
def get_screenings(db: Session = Depends(get_db)):
    return db.query(models.Screening).all()

# Get Seats
@app.get("/seats/{screening_id}")
def get_seats(screening_id: int, db: Session = Depends(get_db)):
    return db.query(models.Seat).filter(models.Seat.screening_id == screening_id).all()

# Book Seat
@app.post("/book/{seat_id}")
def book_seat(seat_id: int, db: Session = Depends(get_db)):
    seat = db.query(models.Seat).filter(models.Seat.id == seat_id).first()

    if not seat:
        return {"error": "Seat not found"}

    if seat.is_booked:
        return {"error": "Already booked ❌"}

    seat.is_booked = True
    db.commit()

    return {"message": f"Seat {seat.seat_number} booked ✅"}

port = int(os.environ.get("PORT", 8000))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=port)
