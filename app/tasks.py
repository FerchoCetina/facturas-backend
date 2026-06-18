from celery import Celery
from celery.schedules import crontab

from app.settings import settings
from app.db import SessionLocal
from app.invoices import get_top_sales_days
from app.emailer import send_top_sales_email

celery_app = Celery(
    "invoice_tasks",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.beat_schedule = {
    "send-top-sales-days-every-morning": {
        "task": "app.tasks.send_daily_top_sales_report",
        "schedule": crontab(hour=8, minute=0),
    }
}


@celery_app.task
def send_daily_top_sales_report():
    db = SessionLocal()

    try:
        rows = get_top_sales_days(db)
        send_top_sales_email(rows)


    finally:
        db.close()


if __name__ == "__main__":
    send_daily_top_sales_report()