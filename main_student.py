from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Pydantic model
class Student(BaseModel):
    id: int
    name: str
    course: str
    marks: float = Field(ge=0, le=100)

# In-memory list
students = []

# Add student
@app.post("/students")
def add_student(student: Student):
    students.append(student)
    return student

# Get all students
@app.get("/students")
def get_students(course: str = None):
    if course:
        return [s for s in students if s.course.lower() == course.lower()]
    return students

# Get one student
@app.get("/students/{id}")
def get_student(id: int):
    for s in students:
        if s.id == id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

# Update student
@app.put("/students/{id}")
def update_student(id: int, student: Student):
    for i, s in enumerate(students):
        if s.id == id:
            students[i] = student
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# Delete student
@app.delete("/students/{id}")
def delete_student(id: int):
    for s in students:
        if s.id == id:
            students.remove(s)
            return {"message": "Student deleted"}
    raise HTTPException(status_code=404, detail="Student not found")