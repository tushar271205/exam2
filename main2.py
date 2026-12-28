
from fastapi import FastAPI

app = FastAPI()

# Home API
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}

# Get student details
@app.get("/student")
def get_student():
    return {
        "roll_no": 101,
        "name": "Rahul",
        "marks": 85
    }

# Calculate percentage
@app.get("/percentage/{marks}/{total}")
def calculate_percentage(marks: int, total: int):
    percentage = (marks / total) * 100

    return {
        "marks": marks,
        "total": total,
        "percentage": percentage
    }
