# project-1013672

# Flashcard Study App
Ikra Latif 
  
1013672

This is a flashcard app with leitner boxes. You can add flashcards, study your cards 
and the app decides when to show each one again.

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