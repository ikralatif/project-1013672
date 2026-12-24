from flask import Flask, render_template, request, redirect, session 
import sqlite3

app = Flask(__name__)
app.secret_key = "flashcard-study-app-x7rheg4hIL02P"

def get_db():
    db = sqlite3.connect("flashcards.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def index():
    return "Hello" 