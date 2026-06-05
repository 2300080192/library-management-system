from database import (add_student_db,get_all_students_db,search_student_db,update_student_db,delete_student_db)
from logger import log_activity

from logger import log_activity
from database import (
    add_student_db,
    search_student_db
)

def add_student():

    while True:
        student_id = input("Enter Student ID: ").strip()

        if student_id.isdigit():
            break

        print("Student ID must contain only numbers.")

    existing_student = search_student_db(student_id)

    if existing_student:
        print("Student ID already exists!")
        return

    while True:
        name = input("Enter Student Name: ").strip()

        if name:
            break

        print("Name cannot be empty.")

    while True:
        department = input("Enter Department: ").strip()

        if department:
            break

        print("Department cannot be empty.")

    while True:
        year = input("Enter Year (1-4): ").strip()

        if year in ["1", "2", "3", "4"]:
            break

        print("Year must be 1, 2, 3, or 4.")

    student = {
        "id": student_id,
        "name": name,
        "department": department,
        "year": year
    }

    add_student_db(student)

    print("Student added successfully!")

    log_activity(
        f"Student Added - ID:{student_id}"
    )


def view_students():

    students = get_all_students_db()

    if not students:
        print("No students found.")
        return

    print("\n===== STUDENT LIST =====")

    for student in students:

        print(f"ID         : {student[0]}")
        print(f"Name       : {student[1]}")
        print(f"Department : {student[2]}")
        print(f"Year       : {student[3]}")
        print("-" * 30)

        
def search_student():
    student_id = input("Enter Student ID: ")

    student = search_student_db(student_id)

    if student:
        print(f"ID         : {student[0]}")
        print(f"Name       : {student[1]}")
        print(f"Department : {student[2]}")
        print(f"Year       : {student[3]}")
    else:
        print("Student not found.")


def delete_student():

    student_id = input("Enter Student ID to delete: ")

    student = search_student_db(student_id)

    if not student:
        print("Student not found.")
        return

    delete_student_db(student_id)

    print("Student deleted successfully!")
    log_activity(
        f"Student Deleted - ID:{student_id}"
    )

def update_student():

    student_id = input("Enter Student ID to update: ")

    student = search_student_db(student_id)

    if not student:
        print("Student not found.")
        return

    name = input("Enter New Name: ")
    department = input("Enter New Department: ")
    year = input("Enter New Year: ")

    update_student_db(
        student_id,
        name,
        department,
        year
    )

    print("Student updated successfully!")