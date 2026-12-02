# Student Management System

A beginner-friendly student management system with a command-line interface
and a Flask web interface. Both use the same local SQLite database.

## Project files

- `main.py` contains the menu, user input, and messages.
- `app.py` provides the Flask web application.
- `database.py` contains the functions that create and work with the database.
- `templates/` contains the web pages.
- `static/style.css` contains the web interface styles.
- `students.db` is created automatically beside `database.py` the first time
  the program runs. It is not included in Git.

## Run the web application

1. Install Flask:

   ```text
   python -m pip install Flask
   ```
2. Start the server:

   ```text
   python app.py
   ```
3. Open the local address printed in the terminal (usually
   `http://127.0.0.1:5000`).

The web interface lets you add, view, edit, and delete student records.

## Run the command-line application

1. Open the `Student-Management-System` folder in VS Code.
2. Select an installed Python interpreter using **Python: Select Interpreter**
   from the Command Palette (`Ctrl+Shift+P`).
3. Open the integrated terminal (**Terminal > New Terminal**).
4. Run:

   ```text
   python main.py
   ```

   On some Windows installations, use `py main.py` instead.
5. Choose a menu option and follow the prompts. Choose **6** to exit.

You can also open `main.py` and select **Run Python File** in VS Code.

## What the program does

1. **Initialize the database:** `main.py` calls `initialize_database()` when
   the application starts. `database.py` creates the `students` table if it
   does not already exist.
2. **Add a student:** enter a positive whole-number ID, name, email, and
   course. IDs must be unique.
3. **Display students:** see all records, ordered by ID.
4. **Search by ID:** show the matching record, or a message if it does not
   exist.
5. **Update a student:** enter the ID and the new name, email, and course.
6. **Delete a student:** enter the ID to remove that record.

Student IDs are stored as integers. The program checks for invalid IDs,
missing details, and basic email input errors. SQLite errors, including
duplicate IDs, are reported in the terminal.

## How the code is organized

`main.py` handles the command-line application flow, and `app.py` handles web
routes and form input. Both call the shared functions in `database.py`, which
handles SQLite connections and SQL queries.

The database functions use SQL placeholders for user-provided values. SQLite
stores the data locally in `students.db`, so records remain available after
the program closes. Set `FLASK_SECRET_KEY` to a private value when deploying
the web application; the built-in key is intended only for local development.
