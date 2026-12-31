# Flashcard Study App
Ikra Latif - 1013672

project-1013672

This is a flashcard app with Leitner boxes. You can add flashcards, study your cards 
and the app decides when to show each one again. It is useful for everyone who wants to study, especially students.

## Demonstration video:
https://youtu.be/VxuGHNv4L_4?si=ZEnt5uMbZR4s73fj

## Instructions for running:
- pip install -r requirements.txt 
- flask run

## Database design
- users (id, username, hash)
- decks (id, user_id, name)
- cards (id, deck_id, front, back, box, next_review)
- reviews (id, card_id, result, reviewed_at)

## Routes
| Route | Methods | What it does |
|---|---|---|
| / | GET | List my decks |
| /register | GET, POST | Create account |
| /login | GET, POST | Log in |
| /logout | GET | Log out |
| /create | GET, POST | Create deck |
| /deck/DECK_ID | GET | Show deck and cards |
| /deck/DECK_ID/add | POST | Add card |
| /deck/DECK_ID/delete | POST | Delete deck |
| /card/CARD_ID/edit | GET, POST | Edit card |
| /card/CARD_ID/delete | POST | Delete card |
| /study/DECK_ID | GET | Study cards due today |
| /card/CARD_ID/review | POST | Save correct/wrong, update box |

## Main pages
- Register, Login: username and password
- My Decks: list of decks, search box
- Deck: add card, list of cards, box number and next review date, edit/delete buttons
- Study: Front of a card, click to see the back, then choose CORRECT or WRONG

## Files purposes
- app.py: the main Flask file with routes, login and database functions.
- helpers.py: my helper functions.
- schema.sql: creates the 4 tables of the database.
- requirements.txt: Python packages for running the app.
- templates/: HTML pages with Jinja.
- static/styles.css: For styling my app.
- static/script.js: To display cards front and back by clicking.
- AI_Log.md: It shows where I used AI.

## Design decisions
- Database: I used 4 tables users, decks, cards, reviews.
- Leitner box: I used leitner box system, it shows difficult cards more and easy cards less. If your answer is correct the card goes up one box (max 5) if it's wrong it goes back to box 1. The review day gaps are 1, 2, 4, 7 and 14 days.
- Search: I used a linear search algorithm for searching decks by their names.
- Auto database: init_db creates tables itself on the first run.

