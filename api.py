
import sqlite3
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from database import (
    get_all_students,
    get_student_by_id,
    get_student_by_name,
    add_student,
    update_student,
    delete_student
)

app = FastAPI(
    title="Student Management API",
    description="REST API with SQLite and CRUD operations",
    version="3.0.0"
)


# Request models
class StudentCreate(BaseModel):
    name: str = Field(min_length=1)
    branch: str = Field(min_length=1)
    cgpa: float = Field(ge=0, le=10)


class StudentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1)
    branch: Optional[str] = Field(default=None, min_length=1)
    cgpa: Optional[float] = Field(default=None, ge=0, le=10)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API",
        "docs": "/docs"
    }


# READ: Get all students
@app.get("/students")
def list_students():
    students = get_all_students()

    return {
        "total": len(students),
        "students": students
    }


# READ: Search by name
@app.get("/students/search/{name}")
def search_student(name: str):
    student = get_student_by_name(name)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# READ: Search by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    student = get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# CREATE: Add student
@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    name = student.name.strip()
    branch = student.branch.strip()

    if not name or not branch:
        raise HTTPException(
            status_code=400,
            detail="Name and branch cannot be empty"
        )

    try:
        new_student = add_student(
            name,
            branch,
            student.cgpa
        )

        return {
            "message": "Student added successfully",
            "student": new_student
        }

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )


# UPDATE: Update student
@app.put("/students/{student_id}")
def edit_student(student_id: int, data: StudentUpdate):
    existing = get_student_by_id(student_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(
            status_code=400,
            detail="Provide at least one field to update"
        )

    if any(value is None for value in updates.values()):
        raise HTTPException(
            status_code=400,
            detail="Update values cannot be null"
        )

    if "name" in updates:
        updates["name"] = updates["name"].strip()

        if not updates["name"]:
            raise HTTPException(
                status_code=400,
                detail="Name cannot be empty"
            )

    if "branch" in updates:
        updates["branch"] = updates["branch"].strip()

        if not updates["branch"]:
            raise HTTPException(
                status_code=400,
                detail="Branch cannot be empty"
            )

    try:
        updated = update_student(student_id, updates)

        return {
            "message": "Student updated successfully",
            "student": updated
        }

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Student name already exists"
        )


# DELETE: Delete student
@app.delete("/students/{student_id}")
def remove_student(student_id: int):
    deleted = delete_student(student_id)

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted
    }
