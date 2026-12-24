from flask import Flask, render_template, request, redirect, session 
import sqlite3
from helpers import warning

app = Flask(__name__)
app.secret_key = "flashcard-study-app-x7rheg4hIL02P"

def get_db():
    db = sqlite3.connect("flashcards.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def index():
    return "Hello" 

@app.route("/register",methods=["GET", "POST"])
def register():
    session.clear()

    if request.method == "POST":
        if not request.form.get("username"):
            return warning("Username is required", 400)
        elif not request.form.get("password"):
            return warning("Password is required", 400)
        elif not request.form.get("confirmation"):
            return warning("Please confirm your password", 400)