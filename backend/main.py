from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import difflib

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Flashcard(BaseModel):
    id: int = 0
    term: str
    definition: str

class AnswerCheck(BaseModel):
    user_answer: str

flashcard_db = {}
study_history = [] 

@app.get("/api/flashcards")
def get_all_cards():
    return list(flashcard_db.values())

@app.post("/api/flashcards")
def create_card(card: Flashcard):
    next_id = max(flashcard_db.keys()) + 1 if flashcard_db else 1
    card.id = next_id
    flashcard_db[next_id] = card
    return card

@app.put("/api/flashcards/{card_id}")
def update_card(card_id: int, updated_card: Flashcard):
    if card_id not in flashcard_db:
        raise HTTPException(status_code=404, detail="Not found")
    updated_card.id = card_id
    flashcard_db[card_id] = updated_card
    return updated_card

@app.delete("/api/flashcards/{card_id}")
def delete_card(card_id: int):
    if card_id not in flashcard_db:
        raise HTTPException(status_code=404, detail="Not found")
    del flashcard_db[card_id]
    return {"message": "Deleted"}

@app.post("/api/flashcards/{card_id}/check")
def check_answer(card_id: int, check: AnswerCheck):
    if card_id not in flashcard_db:
        raise HTTPException(status_code=404, detail="Not found")
        
    correct = flashcard_db[card_id].definition.lower().strip()
    user_ans = check.user_answer.lower().strip()
    
    ratio = difflib.SequenceMatcher(None, user_ans, correct).ratio()
    score = int(ratio * 100)
    
    if score >= 85:
        status = "Sesuai"
        message = "🎉 Luar biasa! Pemahamanmu sangat akurat dan sempurna."
    elif score >= 50:
        status = "Cukup"
        message = "👍 Cukup bagus! Inti definisinya dapet, ayo poles dikit lagi."
    else:
        status = "Belum Sesuai"
        message = "📚 Yuk buka lagi definisinya dan coba ketik ulang pemahamanmu."
    
    result = {
        "status": status,
        "score": score,
        "message": message,
        "correct_definition": flashcard_db[card_id].definition
    }
    
    study_history.append({"status": status, "score": score})
    return result

@app.get("/api/stats")
def get_stats():
    return {
        "total_attempts": len(study_history),
        "history": study_history,
        "total_cards": len(flashcard_db)
    }