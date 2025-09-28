from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import joblib, os
from src.nlp_email.entities import extract_entities
from src.nlp_email.replies import suggest_reply

MODEL_PATH = os.environ.get("MODEL_PATH", "models/model.joblib")

app = FastAPI(title="NLP Email Triage API", version="1.0.0")

class Email(BaseModel):
    subject: str
    body: str
    sender: Optional[str] = None

class TriageResult(BaseModel):
    intent: str
    entities: dict
    reply_suggestion: str

@app.on_event("startup")
def load_model():
    app.state.model = joblib.load(MODEL_PATH)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/triage", response_model=TriageResult)
def triage(email: Email):
    text = f"{email.subject} {email.body}"
    intent = app.state.model.predict([text])[0]
    entities = extract_entities(text)
    reply = suggest_reply(intent, entities)
    return TriageResult(intent=intent, entities=entities, reply_suggestion=reply)
