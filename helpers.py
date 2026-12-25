from flask import render_template, redirect, session
from functools import wraps

def warning(message, code=400):
    return render_template("warning.html", message=message), code

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

