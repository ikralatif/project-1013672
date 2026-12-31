from flask import Flask, render_template, request, redirect, session 
import sqlite3
from helpers import warning, login_required, next_review_date, search_decks
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date 

app = Flask(__name__)
app.secret_key = "flashcard-study-app-x7rheg4hIL02P"

def get_db():
    db = sqlite3.connect("flashcards.db")
    db.row_factory = sqlite3.Row
    return db

# it creates the tables from schema.sql on the first run
def init_db():
    db = get_db()
    table = db.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'users'").fetchone()
    if table is None:
        with open("schema.sql") as f:
            db.executescript(f.read())
        db.commit()

init_db()

@app.route("/")
@login_required
def index():
    db = get_db()
    decks = db.execute("SELECT decks.id, decks.name, COUNT(cards.id) AS card_count FROM decks LEFT JOIN cards ON  cards.deck_id = decks.id WHERE decks.user_id = ? GROUP BY decks.id", (session["user_id"],)).fetchall()
    q = request.args.get("q", "")
    if q:
        decks = search_decks(decks, q)
    return render_template("index.html", decks=decks)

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
        if request.form.get("password") != request.form.get("confirmation"):
            return warning("Passwords do not match", 400)
        db = get_db()
        rows = db.execute("SELECT * FROM users WHERE username = ?", (request.form.get("username"),)).fetchall()
        if len(rows) != 0:
            return warning("Username already exists", 400)
        hash = generate_password_hash(request.form.get("password"))
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", (request.form.get("username"), hash))
        db.commit()
        return redirect("/login")

    return render_template("register.html")

@app.route("/login",methods=["GET", "POST"])
def login():
    session.clear()

    if request.method == "POST":
        if not request.form.get("username"):
            return warning("Username is required", 400)
        elif not request.form.get("password"):
            return warning("Password is required", 400)

        db = get_db()
        rows = db.execute("SELECT * FROM users WHERE username = ?", (request.form.get("username"),)).fetchall()

        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return warning("Wrong username or password", 400)

        session["user_id"] = rows[0]["id"]
        return redirect("/")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        name = request.form.get("name")
        if not name: 
            return warning("Please enter a name for your deck", 400)
        
        db = get_db()
        db.execute("INSERT INTO decks (name, user_id) VALUES (?, ?)", (name, session["user_id"]))
        db.commit()
        return redirect("/")
        
    return render_template("create.html")

@app.route("/deck/<int:deck_id>")
@login_required
def deck(deck_id):
    db = get_db()
    deck = db.execute("SELECT * FROM decks WHERE id = ? AND user_id = ?", (deck_id, session["user_id"])).fetchone()
    if deck is None:
        return warning("Deck not found", 404)
    
    cards = db.execute("SELECT * FROM cards WHERE deck_id = ?", (deck_id,)).fetchall()
    return render_template("deck.html", deck=deck, cards=cards)

@app.route("/deck/<int:deck_id>/add", methods=["POST"])
@login_required
def add(deck_id):
    db = get_db()
    deck = db.execute("SELECT * FROM decks WHERE id = ? AND user_id = ?", (deck_id, session["user_id"])).fetchone()
    if deck is None:
        return warning("Deck not found", 404)

    if request.method == "POST":
        front = request.form.get("front")
        back = request.form.get("back")
        if not front or not back:
            return warning("Front and back of the card required", 400)
        db.execute("INSERT INTO cards (deck_id, front, back, next_review) VALUES (?, ?, ?, ?)", (deck_id, front, back, date.today().isoformat()))
        db.commit()
        return redirect(f"/deck/{deck_id}")


@app.route("/card/<int:card_id>/delete", methods=["POST"])
@login_required
def delete_card(card_id):
    db = get_db()
    card = db.execute("SELECT cards.id, cards.deck_id FROM cards JOIN decks ON cards.deck_id = decks.id WHERE cards.id = ? AND decks.user_id = ?", (card_id, session["user_id"])).fetchone()
    if card is None:
        return warning("Card not found", 404)
    db.execute("DELETE FROM cards WHERE id = ?", (card_id,))
    db.commit()
    return redirect(f"/deck/{card['deck_id']}")

@app.route("/deck/<int:deck_id>/delete", methods=["POST"])
@login_required
def delete_deck(deck_id):
    db = get_db()
    deck = db.execute("SELECT * FROM decks WHERE id = ? AND user_id = ?", (deck_id, session["user_id"])).fetchone()
    if deck is None:
        return warning("Deck not found", 404)
    db.execute("DELETE FROM cards WHERE deck_id = ?", (deck_id,))
    db.execute("DELETE FROM decks WHERE id = ?", (deck_id,))
    db.commit()
    return redirect("/")

@app.route("/study/<int:deck_id>")
@login_required
def study(deck_id):
    db = get_db()
    deck = db.execute("SELECT * FROM decks WHERE id = ? AND user_id = ?", (deck_id, session["user_id"])).fetchone()
    if deck is None:
        return warning("Deck not found", 404)
    today = date.today().isoformat()
    card = db.execute("SELECT * FROM cards WHERE deck_id = ? AND next_review <= ? ORDER BY box LIMIT 1", (deck_id, today)).fetchone()
    return render_template("study.html", deck=deck, card=card)

# If it's correct box +1 (max 5), if it's wrong box 1
@app.route("/card/<int:card_id>/review", methods=["POST"])
@login_required
def review(card_id):
    db = get_db()
    card = db.execute("SELECT cards.id, cards.deck_id, cards.box FROM cards JOIN decks ON cards.deck_id = decks.id WHERE cards.id = ? AND decks.user_id = ?", (card_id, session["user_id"])).fetchone()
    if card is None:
        return warning("Card not found", 404)
    
    result = request.form.get("result")
    if result not in ("correct", "wrong"):
        return warning("No result", 400)
    if result == "correct":
        box = min(card["box"] +1, 5)
    else:
        box = 1

    db.execute("UPDATE cards SET box = ?, next_review = ? WHERE id = ?", (box, next_review_date(box), card_id))
    db.execute("INSERT INTO reviews (card_id, result) VALUES (?, ?)", (card_id, result))
    db.commit()
    return redirect(f"/study/{card['deck_id']}")
    
@app.route("/card/<int:card_id>/edit", methods = ["GET", "POST"])
@login_required
def edit(card_id):
    db = get_db()
    card = db.execute("SELECT cards.id, cards.deck_id, cards.front, cards.back FROM cards JOIN decks ON cards.deck_id = decks.id WHERE cards.id = ? AND decks.user_id = ?", (card_id, session["user_id"])).fetchone()
    if card is None:
        return warning("Card not found", 404)

    if request.method == "POST":
        front = request.form.get("front")
        back = request.form.get("back")
        if not front or not back:
            return warning("Fill both sides", 400)
        db.execute("UPDATE cards SET front = ?, back = ? WHERE id =?", (front, back, card_id))
        db.commit()
        return redirect(f"/deck/{card['deck_id']}")

    return render_template("edit.html", card=card)
                                