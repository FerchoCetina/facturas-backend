# Invoice Query API

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
uvicorn app.main:app --reload
```


## Worker

```bash
celery -A app.tasks.celery_app worker --loglevel=info
```

## Scheduler

```bash
celery -A app.tasks.celery_app beat --loglevel=info
```

## Tests

```bash
pytest
```