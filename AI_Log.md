## 20.12.2026 Claude:
Prompt: Are my plan, routes, tables and project file structure correct? Should I add something? Is my SQL schema correct?
What I used: It said that I should add .gitignore, and corrected a few route names and methods. It said that I should add autoincrement and corrected a few syntax mistakes.
What I changed: I added .gitignore, corrected my mistakes and added what was missing. I wrote the final schema and plan myself.

## 24.12.2026 Claude:
Prompt: What is Jinja, give me an example. How to connect SQL to Python. How to ignore the pycache folder. I also sent photos of my layout and app.py and asked if they were correct.
What I used: Explanation of Jinja, how sqlite3 connects, adding __pycache__ to .gitignore. Claude pointed at wrong lines in my code.
What I changed: I wrote layout.html and my templates myself, wrote get_db, added __pycache__ to .gitignore and fixed the wrong lines.

## 24.12.2026, 25.12.2026 Youtube + Claude:
For register, login and the warning page I watched the CS50 Finance video (https://www.youtube.com/watch?v=DhtWTUrGHNM) as a reference.
Claude Prompt: Is my register route correct? What is a hash? How should I write SQL if I don't know the values? What is a secret key? What is a login_required decorator? How do I check the database? I sent photos of my routes and asked If they are correct and examples.
What I used: Explanation of password hashing, ? placeholders in SQL, sessions and secret key, the decorator pattern with functools.wraps, short examples. Claude pointed at wrong lines.
What I changed: I wrote register, login, logout myself and fixed my mistakes (parentheses in check_password_hash, missing import).

## 26.12.2026 Claude:
Prompt: What is a Leitner box, what is the logic, give me an example. Is my JS correct? Help with the study page and the review route. I sent photos of my app.py, templates and script.js and asked if they were correct.
What I used: Explanation of Leitner boxes. help with delete queries (ownership check with JOIN). Claude pointed at wrong lines.
What I changed: I wrote next_review_date, the study route, the review route, study.html and script.js myself and fixed my errors (column names, quotes, indentation).

## 28.12.2026 Claude:
Prompt: Help how to edit a card, how to add a search algorithm. I sent photos of app.py, helpers.py and templates and asked if they were correct.
What I used: Outline of the edit route and search function. Claude pointed at typos in my code.
What I changed: I wrote the SQL and the code myself and wrote the search_decks algorithm with help. I fixed the typos.

## 29.12.2026 - Claude 
- Prompt: How to create the database automatically for a clean copy.
- What I used : an init_db skeleton.
- What I changed: I wrote the init_db with help and ran and tested everything.

## 30.12.2026 - Claude 
- Prompt: How to show the number of cards in decks. I sent photos of that SQL and asked if it was correct. 
- What I used: A SQL skeleton with LEFT JOIN, COUNT and GROUP BY with blanks.
- What I changed: I filled in the blanks, fixed my own typos and tested it in the browser.

## 30.12.2026 - Claude 
- Prompt: Asked for help with the CSS and the design of the app (sizes, padding sizes, margin sizes, gap sizes, px sizes,layout of login, and study card)
- What I used: All the size suggestions, help for the card style.
- What I changed: I chose my own colours, changed values, fixed syntax errors myself and tested every page in the browser. 

## 31.12.2026 - Claude
- Prompt: I sent my project and asked if it was all correct and according to the brief.
- What I used: Small fixes (small typo and warning page link).
- What I changed: I fixed the mistakes myself.