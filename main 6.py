import os
import mysql.connector
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "studentuser"),
        password=os.getenv("DB_PASSWORD", "studentpass"),
        database=os.getenv("DB_NAME", "college")
    )

@app.on_event("startup")
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            marks INT
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


class Student(BaseModel):
    name: str
    marks: int


@app.get("/")
def home():
    return {"message": "Student API is running!"}


@app.post("/students")
def add_student(student: Student):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, marks) VALUES (%s, %s)",
        (student.name, student.marks)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Student added successfully"}


@app.get("/students")
def get_students():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data