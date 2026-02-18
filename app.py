from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("database.db")

with get_db() as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)

@app.route("/", methods=["GET", "POST"])
def index():
    db = get_db()
    if request.method == "POST":
        task = request.form["task"]
        db.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        db.commit()
        return redirect(url_for("index"))

    tasks = db.execute("SELECT * FROM tasks").fetchall()
    return render_template("index.html", tasks=tasks)

@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (id,))
    db.commit()
    return redirect(url_for("index"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    if request.method == "POST":
        new_task = request.form["task"]
        db.execute("UPDATE tasks SET task=? WHERE id=?", (new_task, id))
        db.commit()
        return redirect(url_for("index"))

    task = db.execute("SELECT * FROM tasks WHERE id=?", (id,)).fetchone()
    return render_template("edit.html", task=task)

if __name__ == "__main__":
    app.run(debug=True)
