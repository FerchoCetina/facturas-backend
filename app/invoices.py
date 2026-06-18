from datetime import date
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.settings import settings


def get_invoices_by_range(db: Session, start_date: date, end_date: date):
    query = text(f"""
        SELECT *
        FROM invoices
        WHERE DATE({settings.invoice_date_column}) BETWEEN :start_date AND :end_date
        ORDER BY {settings.invoice_date_column} DESC
    """)

    rows = db.execute(query, {
        "start_date": start_date,
        "end_date": end_date,
    }).mappings().all()

    return [dict(row) for row in rows]


def get_top_sales_days(db: Session):
    query = text(f"""
        SELECT 
            DATE({settings.invoice_date_column}) AS sale_date,
            SUM({settings.invoice_total_column}) AS total_sold,
            COUNT(*) AS invoice_count
        FROM invoices
        GROUP BY DATE({settings.invoice_date_column})
        ORDER BY total_sold DESC
        LIMIT 10
    """)

    rows = db.execute(query).mappings().all()
    return [dict(row) for row in rows]