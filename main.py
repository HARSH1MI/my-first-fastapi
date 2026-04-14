from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="My First API")

# --- Our Server-Side Lists ---
cities = ["Chennai", "Pune", "Bangalore", "Hyderabad"]
songs = ["Bohemian Rhapsody", "american weeding", "Hotel California"]
students = [
    {"id": 1, "name": "Harsh", "course": "BCA Data Science"},
    {"id": 2, "name": "rakesh", "course": "Computer Science"}
]

# --- Data Model for adding a student ---
class Student(BaseModel):
    id: int
    name: str
    course: str

class City(BaseModel):
    name: str    

# --- Routes ---
@app.get("/")
def home():
    return {"message": "Welcome to my very first API!"}

@app.get("/cities")
def get_cities():
    return {"cities": cities}

@app.get("/songs")
def get_songs():
    return {"songs": songs}

@app.get("/students")
def get_students():
    return {"students": students}

@app.post("/students")
def add_student(new_student: Student):
    students.append(new_student.model_dump())
    return {"message": "Student added successfully!", "student": new_student}

@app.post("/cities")
def add_city(new_city: City):
    # This takes the name of the new city and adds it to our list
    cities.append(new_city.name)
    return {"message": "City added successfully!", "city": new_city.name}