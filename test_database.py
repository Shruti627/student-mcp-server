
from database import (
    DB_PATH,
    init_db,
    get_all_students,
    get_student_by_id,
    get_student_by_name,
    add_student,
    update_student,
    delete_student
)


def display_students():
    print("\n========== STUDENT DATABASE ==========")
    print("Database Path:", DB_PATH.resolve())
    print("Database Exists:", DB_PATH.is_file())

    students = get_all_students()

    print("Total Students:", len(students))
    print("-" * 55)
    print(f"{'ID':<5} {'NAME':<18} {'BRANCH':<12} {'CGPA':<8}")
    print("-" * 55)

    for student in students:
        print(
            f"{student['id']:<5} "
            f"{student['name']:<18} "
            f"{student['branch']:<12} "
            f"{student['cgpa']:<8}"
        )

    print("=" * 55)


if __name__ == "__main__":

    # Initialize database
    init_db()

    # Display all records
    display_students()

    # Test search by ID
    print("\nTEST: Search Student By ID")
    print(get_student_by_id(1))

    # Test search by name
    print("\nTEST: Search Student By Name")
    print(get_student_by_name("Shruti"))

    # Test adding a student
    print("\nTEST: Add Student")
    try:
        result = add_student("TestStudent", "CSE", 8.5)
        print(result)
    except Exception as e:
        print("Add Error:", e)

    display_students()

    # Test updating a student
    print("\nTEST: Update Student")
    students = get_all_students()

    test_student = next(
        (s for s in students if s["name"] == "TestStudent"),
        None
    )

    if test_student:
        print(
            update_student(
                test_student["id"],
                {"cgpa": 9.0}
            )
        )

    display_students()

    # Test deleting a student
    print("\nTEST: Delete Student")

    if test_student:
        print(delete_student(test_student["id"]))

    display_students()

    print("\nALL DATABASE TESTS COMPLETED!")
