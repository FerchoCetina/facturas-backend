from datetime import date
from fastapi import FastAPI, Depends, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.db import get_db
from app.invoices import get_invoices_by_range
from app.cache import get_cache, set_cache

app = FastAPI(title="Invoice Query API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get(
    "/invoices",
    tags=["Invoices"],
    summary="Get invoices by date range",
)
def invoices(
    start_date: date = Query(...),
    end_date: date = Query(...),
    db: Session = Depends(get_db),
):
    if start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date must be before or equal to end_date",
        )

    cache_key = f"invoices:{start_date}:{end_date}"
    cached = get_cache(cache_key)

    if cached:
        return {
            "source": "cache",
            "data": cached,
        }

    data = get_invoices_by_range(db, start_date, end_date)
    set_cache(cache_key, data)

    return {
        "source": "database",
        "data": data,
    }