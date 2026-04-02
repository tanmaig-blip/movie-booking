from backend.database import SessionLocal, engine
from backend import models

models.Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Add Movies
movies = ["Avengers", "Inception", "Interstellar"]

for m in movies:
    db.add(models.Movie(title=m))

db.commit()

# Add Screenings
screenings = [
    {"movie_id": 1, "time": "10:00 AM"},
    {"movie_id": 2, "time": "1:00 PM"},
    {"movie_id": 3, "time": "6:00 PM"},
]

for s in screenings:
    db.add(models.Screening(**s))

db.commit()

# Add Seats (10 seats per screening)
for screening_id in range(1, 4):
    for i in range(1, 11):
        seat = models.Seat(
            screening_id=screening_id,
            seat_number=f"S{i}",
            is_booked=False
        )
        db.add(seat)

db.commit()

print("Dummy data inserted 🚀")