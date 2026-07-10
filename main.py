from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class Student(BaseModel):
    id : int
    name : str
    age : int
    department: str

students = []

@app.get("/")
def home():
    return{
        "message: Welcome to Student Management API"
    }

@app.post("/students")
def add_student(student:Student):
    students.append(student)
    return{
        "message": "Student Added successfully",
        "student": student
    }

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    return {"message: Student not found"}

@app.put("/students/{student_id}")
def update_student(student_id: int,updated_student:Student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
            return{
                "message":"Student updated Sucessfully."
            }
    return {"message":"Student not found."}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            deleted_student = students.pop(index)
            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    return {"message": "Student not found"}