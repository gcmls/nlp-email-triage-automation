# NLP Email Triage & Auto-Reply (Full)
This project trains a baseline intent classifier from sample emails, serves a FastAPI endpoint, and provides a Streamlit UI for human-in-the-loop triage.

## Quickstart
```bash
make setup
make train        # trains and saves models/model.joblib
make serve-api    # runs FastAPI at :8000
make serve-ui     # runs Streamlit at :8501
```
Open: API docs at http://localhost:8000/docs and UI at http://localhost:8501

## Features
- Baseline TF-IDF + LogisticRegression for intents (support, billing, sales)
- Simple regex-based entity extraction (invoice/order/date patterns)
- Reply suggestion template with guardrails
- FastAPI (+ Pydantic) and Streamlit UI
- Tests (pytest) and CI (GitHub Actions)
