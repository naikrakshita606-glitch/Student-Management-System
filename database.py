"""Database functions for the student management system."""

import sqlite3
from contextlib import closing
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().with_name("students.db")


def initialize_database():
    """Create the students table if it does not already exist."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    student_id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL,
                    course TEXT NOT NULL
                )
                """
            )


def add_student(student_id, name, email, course):
    """Save a student in the database."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            connection.execute(
                """
                INSERT INTO students (student_id, name, email, course)
                VALUES (?, ?, ?, ?)
                """,
                (student_id, name, email, course),
            )


def get_all_students():
    """Return all students, ordered by ID."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        return connection.execute(
            """
            SELECT student_id, name, email, course
            FROM students
            ORDER BY student_id
            """
        ).fetchall()


def get_student_by_id(student_id):
    """Return one student, or None if the ID is not in the database."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        return connection.execute(
            """
            SELECT student_id, name, email, course
            FROM students
            WHERE student_id = ?
            """,
            (student_id,),
        ).fetchone()


def update_student(student_id, name, email, course):
    """Update a student's details and return whether a row was changed."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            cursor = connection.execute(
                """
                UPDATE students
                SET name = ?, email = ?, course = ?
                WHERE student_id = ?
                """,
                (name, email, course, student_id),
            )
        return cursor.rowcount > 0


def delete_student(student_id):
    """Delete a student and return whether a row was removed."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            cursor = connection.execute(
                "DELETE FROM students WHERE student_id = ?",
                (student_id,),
            )
        return cursor.rowcount > 0
