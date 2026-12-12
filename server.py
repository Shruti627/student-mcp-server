
import sqlite3
from mcp.server.fastmcp import FastMCP
# uvicorn api:app --reload
from database import (
    DB_PATH,
    get_all_students as db_get_all_students,
    get_student_by_id as db_get_student_by_id,
    get_student_by_name as db_get_student_by_name,
    add_student as db_add_student,
    update_student as db_update_student,
    delete_student as db_delete_student,
)

mcp = FastMCP("Student Management Server")


# READ: Get all students
@mcp.tool()
def get_all_students():
    """Get all student records."""
    return db_get_all_students()


# READ: Get student by ID
@mcp.tool()
def get_student_by_id(student_id: int):
    """Find a student using their ID."""

    student = db_get_student_by_id(student_id)

    if student is None:
        return {"error": f"No student found with ID {student_id}"}

    return student


# READ: Get student by name
@mcp.tool()
def get_student_by_name(name: str):
    """Find a student using their name."""

    student = db_get_student_by_name(name)

    if student is None:
        return {"error": f"Student {name} not found"}

    return student


# CREATE: Add student
@mcp.tool()
def add_student(name: str, branch: str, cgpa: float):
    """Add a new student to the database."""

    name = name.strip()
    branch = branch.strip()

    if not name or not branch:
        return {"error": "Name and branch cannot be empty"}

    if not 0 <= cgpa <= 10:
        return {"error": "CGPA must be between 0 and 10"}

    try:
        student = db_add_student(name, branch, cgpa)

        return {
            "message": "Student added successfully",
            "student": student
        }

    except sqlite3.IntegrityError:
        return {"error": "Student already exists"}


# UPDATE: Update student
@mcp.tool()
def update_student(
    student_id: int,
    name: str = None,
    branch: str = None,
    cgpa: float = None
):
    """Update one or more fields of an existing student."""

    existing = db_get_student_by_id(student_id)

    if existing is None:
        return {"error": f"No student found with ID {student_id}"}

    updates = {}

    if name is not None:
        if not name.strip():
            return {"error": "Name cannot be empty"}
        updates["name"] = name.strip()

    if branch is not None:
        if not branch.strip():
            return {"error": "Branch cannot be empty"}
        updates["branch"] = branch.strip()

    if cgpa is not None:
        if not 0 <= cgpa <= 10:
            return {"error": "CGPA must be between 0 and 10"}
        updates["cgpa"] = cgpa

    if not updates:
        return {"error": "Provide at least one field to update"}

    try:
        updated = db_update_student(student_id, updates)

        return {
            "message": "Student updated successfully",
            "student": updated
        }

    except sqlite3.IntegrityError:
        return {"error": "Student name already exists"}


# DELETE: Delete student
@mcp.tool()
def delete_student(student_id: int):
    """Delete a student using their ID."""

    student = db_delete_student(student_id)

    if student is None:
        return {"error": f"No student found with ID {student_id}"}

    return {
        "message": "Student deleted successfully",
        "deleted_student": student
    }


# DEBUG: Check database connection
@mcp.tool()
def debug_database_connection():
    """Show database path, record count and all student records."""

    students = db_get_all_students()

    return {
        "database_path": str(DB_PATH.resolve()),
        "database_exists": DB_PATH.is_file(),
        "student_count": len(students),
        "students": students
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
