from flask import render_template

def warning(message, code=400):
    return render_template("warning.html", message=message), code
