PY=python

.PHONY: setup lint test train serve-api serve-ui format docker-build

setup:
	$(PY) -m pip install -e .[dev]

lint:
	ruff check . && black --check . && isort --check-only .

format:
	black . && isort .

test:
	pytest -q --maxfail=1 --disable-warnings

train:
	$(PY) -m src.nlp_email.train

serve-api:
	uvicorn api.main:app --reload --port 8000

serve-ui:
	streamlit run ui/App.py

docker-build:
	docker build -t nlp-email-api -f docker/Dockerfile.api .
	docker build -t nlp-email-ui -f docker/Dockerfile.ui .
