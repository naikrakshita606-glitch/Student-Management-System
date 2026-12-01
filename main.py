"""Command-line application for managing student records."""

import sqlite3

import database


def read_student_id():
    """Ask for a positive whole-number student ID."""
    student_id = int(input("Student ID: ").strip())
    if student_id <= 0:
        raise ValueError("Student ID must be a positive whole number.")
    return student_id


def read_student_details():
    """Ask for the student's name, email, and course."""
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    course = input("Course: ").strip()

    if not name or not email or not course:
        raise ValueError("Name, email, and course cannot be empty.")
    if "@" not in email:
        raise ValueError("Please enter an email address containing @.")

    return name, email, course


def print_student(student):
    """Display one student record."""
    print(f"ID: {student[0]}")
    print(f"Name: {student[1]}")
    print(f"Email: {student[2]}")
    print(f"Course: {student[3]}")


def add_student():
    student_id = read_student_id()
    name, email, course = read_student_details()
    database.add_student(student_id, name, email, course)
    print("Student added successfully.")


def display_students():
    students = database.get_all_students()
    if not students:
        print("No student records found.")
        return

    print(f"\n{'ID':<8} {'Name':<24} {'Email':<32} Course")
    print("-" * 80)
    for student in students:
        print(f"{student[0]:<8} {student[1]:<24} {student[2]:<32} {student[3]}")


def search_student():
    student = database.get_student_by_id(read_student_id())
    if student is None:
        print("No student found with that ID.")
        return
    print_student(student)


def update_student():
    student_id = read_student_id()
    name, email, course = read_student_details()
    if database.update_student(student_id, name, email, course):
        print("Student updated successfully.")
    else:
        print("No student found with that ID.")


def delete_student():
    student_id = read_student_id()
    if database.delete_student(student_id):
        print("Student deleted successfully.")
    else:
        print("No student found with that ID.")


def main():
    try:
        database.initialize_database()
    except sqlite3.Error as error:
        print(f"Could not initialize the database: {error}")
        return

    actions = {
        "1": add_student,
        "2": display_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
    }

    while True:
        print(
            "\nStudent Management System\n"
            "1. Add student\n"
            "2. Display all students\n"
            "3. Search student by ID\n"
            "4. Update student\n"
            "5. Delete student\n"
            "6. Exit"
        )
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        if choice not in actions:
            print("Please choose a number from 1 to 6.")
            continue

        try:
            actions[choice]()
        except ValueError as error:
            print(f"Invalid input: {error}")
        except sqlite3.IntegrityError:
            print("A student with that ID already exists.")
        except sqlite3.Error as error:
            print(f"Database error: {error}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nApplication closed.")
