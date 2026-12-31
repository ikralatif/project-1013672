from flask import render_template, redirect, session
from functools import wraps
from datetime import date, timedelta 

def warning(message, code=400):
    return render_template("warning.html", message=message), code

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

# Review day that depends on the box number.
def next_review_date(box):
    days = {1: 1, 2: 2, 3: 4, 4: 7, 5: 14}
    return (date.today()+ timedelta(days=days[box])).isoformat()

# Linear search for searching the decks by their names
def search_decks(decks, query):
    result = []
    query = query.lower()
    for deck in decks:
        if query in deck["name"].lower():
            result.append(deck)
    return result
