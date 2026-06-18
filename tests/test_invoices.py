from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_invoices_requires_dates():
    response = client.get("/invoices")
    assert response.status_code == 422


def test_invoices_invalid_range():
    response = client.get(
        "/invoices?start_date=2024-12-31&end_date=2024-01-01"
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "start_date must be before or equal to end_date"