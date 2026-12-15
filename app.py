from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "bugs.db"


# Connect to SQLite database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create bugs table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT DEFAULT 'Open'
        )
    """)

    conn.commit()
    conn.close()


# Home page - Display all reported bugs
@app.route("/")
def index():
    conn = get_db_connection()
    bugs = conn.execute("SELECT * FROM bugs ORDER BY id DESC").fetchall()
    conn.close()

    return render_template("index.html", bugs=bugs)


# Report a new bug
@app.route("/report", methods=["POST"])
def report_bug():
    title = request.form["title"]
    description = request.form["description"]
    category = request.form["category"]
    severity = request.form["severity"]

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO bugs (title, description, category, severity, status)
        VALUES (?, ?, ?, ?, ?)
    """, (title, description, category, severity, "Open"))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Update bug status
@app.route("/update/<int:bug_id>", methods=["POST"])
def update_bug(bug_id):
    status = request.form["status"]

    conn = get_db_connection()

    conn.execute(
        "UPDATE bugs SET status = ? WHERE id = ?",
        (status, bug_id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Delete a reported bug
@app.route("/delete/<int:bug_id>", methods=["POST"])
def delete_bug(bug_id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM bugs WHERE id = ?",
        (bug_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Start application
if __name__ == "__main__":
    create_table()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )


# Testing automatic Jenkins build trigger
