from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app =FastAPI()


db=mysql.connector.connect(
    host="mysql-db",
    user="studentuser",
    password="student123",
    database="studentdb"
)

cursor = db.cursor(dictionary=True)

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    course VARCHAR(100),
    age INT
)
""")

class Student(BaseModel):
    name:str
    course:str
    age:int
    
@app.post("/students")
def add_student(student:Student):
    
    sql="""
    INSERT INTO students(name,course,age)
    VALUES(%s,%s,%s)
    """
    
    values= (student.name,student.course,student.age)
    
    cursor.execute(sql, values)
    db.commit()
    
    return {
        "message":"Student added successfully",
        "id": cursor.lastrowid
    }
    
@app.get("/students")
def get_students():
    
    cursor.execute("SELECT * FROM students")
    
    return cursor.fetchall()