from flask import Flask, render_template, request, redirect, url_for, g
from flaskwebgui import FlaskUI
import sqlite3

app = Flask(__name__)
DATABASE = "DO NOT EDIT - cam testing\stable2\experiment.db"


# ---------- Database Helpers ----------

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

def clear_db():
    db = get_db()
    db.execute("DELETE FROM experiment")
    db.commit()

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS experiment (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            productName TEXT, 
            experimentNumber INTEGER, 
            replicateNumber INTEGER, 
            side TEXT, 
            amplitude INTEGER, 
            peakFrequency REAL, 
            duration REAL, 
            notes TEXT, 
            createdAt TEXT)
    """)
    db.commit()
    db.close()

    # ---------- Routes ----------

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/setup")
def setup():
    return render_template("setup.html")


@app.route("/record", methods = ['POST'])
def record():

    productName = request.form.get('myProductName')
    experimentNumber = request.form.get('myExperimentNumber')
    replicateNumber = request.form.get('myReplicateNumber')
    side = request.form.get('mySide')
    amplitude = request.form.get('myAmplitude')
    notes = request.form.get('myNotes')

    db = get_db()
    db.execute("INSERT INTO experiment (productName, experimentNumber, replicateNumber, side, amplitude, notes) VALUES (?, ?, ?, ?, ?, ?)", 
               (productName, experimentNumber, replicateNumber, side, amplitude, notes))
    db.commit()

    return render_template("record.html")

# ---------- Run App ----------

if __name__ == "__main__":
    init_db()
    FlaskUI(app=app, server="flask", fullscreen=True).run() 