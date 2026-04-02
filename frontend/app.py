import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("🎬 Movie Booking System")

# Movies
st.header("🎥 Movies")
movies = requests.get(f"{API}/movies").json()

for m in movies:
    st.write(f"{m['id']} - {m['title']}")

# Screenings
st.header("⏰ Screenings")
screenings = requests.get(f"{API}/screenings").json()

for s in screenings:
    st.write(f"Screening {s['id']} → Movie {s['movie_id']} at {s['time']}")

# Select Screening
screening_id = st.number_input("Enter Screening ID", min_value=1, step=1)

if st.button("Show Seats"):
    seats = requests.get(f"{API}/seats/{screening_id}").json()

    st.subheader("Seats")
    for seat in seats:
        status = "❌ Booked" if seat["is_booked"] else "✅ Available"
        st.write(f"{seat['id']} - {seat['seat_number']} → {status}")

# Book Seat
seat_id = st.number_input("Enter Seat ID to Book", min_value=1, step=1)

if st.button("Book Seat"):
    res = requests.post(f"{API}/book/{seat_id}").json()
    st.success(res)