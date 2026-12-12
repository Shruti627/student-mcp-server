
import sqlite3
from pathlib import Path
from contextlib import contextmanager

# Shared database path
DB_PATH = Path(__file__).resolve().parent / "students.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                branch TEXT NOT NULL,
                cgpa REAL NOT NULL CHECK(cgpa >= 0 AND cgpa <= 10)
            )
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]

        if count == 0:
            conn.executemany("""
                INSERT INTO students (name, branch, cgpa)
                VALUES (?, ?, ?)
            """, [
                ("Shruti", "ECE", 9.67),
                ("Rahul", "CSE", 8.9),
                ("Priya", "IT", 9.2)
            ])


# READ: Get all students
def get_all_students():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


# READ: Get student by ID
def get_student_by_id(student_id: int):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        return dict(row) if row else None


# READ: Get student by name
def get_student_by_name(name: str):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE name = ?",
            (name.strip(),)
        ).fetchone()

        return dict(row) if row else None


# CREATE: Add student
def add_student(name: str, branch: str, cgpa: float):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO students (name, branch, cgpa)
            VALUES (?, ?, ?)
        """, (name.strip(), branch.strip(), cgpa))

        student_id = cursor.lastrowid

        row = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        return dict(row)


# UPDATE: Update student details
def update_student(student_id: int, updates: dict):
    allowed_fields = {"name", "branch", "cgpa"}

    updates = {
        key: value
        for key, value in updates.items()
        if key in allowed_fields
    }

    if not updates:
        return get_student_by_id(student_id)

    if "name" in updates:
        updates["name"] = updates["name"].strip()

    if "branch" in updates:
        updates["branch"] = updates["branch"].strip()

    set_clause = ", ".join(
        f"{column} = ?" for column in updates
    )

    values = list(updates.values()) + [student_id]

    with get_connection() as conn:
        cursor = conn.execute(
            f"UPDATE students SET {set_clause} WHERE id = ?",
            values
        )

        if cursor.rowcount == 0:
            return None

        row = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        return dict(row)


# DELETE: Delete student
def delete_student(student_id: int):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if row is None:
            return None

        student = dict(row)

        conn.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        return student


# Initialize database
init_db()



# Display all students in console
if __name__ == "__main__":
    students = get_all_students()

    print("\n========== STUDENT DATABASE ==========")

    for student in students:
        print(f"""
ID     : {student['id']}
Name   : {student['name']}
Branch : {student['branch']}
CGPA   : {student['cgpa']}
---------------------------------------
""")