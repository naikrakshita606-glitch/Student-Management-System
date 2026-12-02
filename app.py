"""Flask web application for managing student records."""

import os
import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for

import database


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY", "student-management-development-key"
)
database.initialize_database()


def read_student_form(include_id=False):
    """Validate and return the submitted student details."""
    student_id = None
    if include_id:
        try:
            student_id = int(request.form.get("student_id", "").strip())
        except ValueError:
            raise ValueError("Student ID must be a positive whole number.") from None
        if student_id <= 0:
            raise ValueError("Student ID must be a positive whole number.")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()

    if not name or not email or not course:
        raise ValueError("Name, email, and course cannot be empty.")
    if "@" not in email:
        raise ValueError("Please enter a valid email address.")

    if include_id:
        return student_id, name, email, course
    return name, email, course


@app.get("/")
def index():
    return render_template("index.html", students=database.get_all_students())


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            student_id, name, email, course = read_student_form(include_id=True)
            database.add_student(student_id, name, email, course)
        except ValueError as error:
            flash(str(error), "error")
            return render_template("add_student.html"), 400
        except sqlite3.IntegrityError:
            flash("A student with that ID already exists.", "error")
            return render_template("add_student.html"), 409

        flash("Student added successfully.", "success")
        return redirect(url_for("index"))

    return render_template("add_student.html")


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    student = database.get_student_by_id(student_id)
    if student is None:
        flash("No student found with that ID.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        try:
            name, email, course = read_student_form()
        except ValueError as error:
            flash(str(error), "error")
            return render_template("edit_student.html", student=student), 400

        database.update_student(student_id, name, email, course)
        flash("Student updated successfully.", "success")
        return redirect(url_for("index"))

    return render_template("edit_student.html", student=student)


@app.post("/delete/<int:student_id>")
def delete_student(student_id):
    if database.delete_student(student_id):
        flash("Student deleted successfully.", "success")
    else:
        flash("No student found with that ID.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()
