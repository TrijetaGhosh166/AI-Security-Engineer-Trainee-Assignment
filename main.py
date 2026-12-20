from fastapi import FastAPI

app = FastAPI()

students = [
    {"name": "Trijeta", "score": 85},
    {"name": "Sayani", "score": 72},
    {"name": "Souvik", "score": 91},
    {"name": "Rohit", "score": 78},
    {"name": "Ananya", "score": 88},
    {"name": "Riya", "score": 95},
    {"name": "Aarav", "score": 80},
    {"name": "Ishita", "score": 92},
    {"name": "Aditya", "score": 76},
    {"name": "Priya", "score": 89},
    {"name": "Karan", "score": 83},
    {"name": "Sneha", "score": 90},
    {"name": "Rohan", "score": 77},
    {"name": "Anika", "score": 94},
    {"name": "Vivaan", "score": 81},
    {"name": "Aanya", "score": 87},
    {"name": "Kabir", "score": 79},
    {"name": "Myra", "score": 93},
    {"name": "Devansh", "score": 82},
    {"name": "Isha", "score": 86},
]

@app.get("/students")
def get_students():
    return students