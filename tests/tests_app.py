# Testing ke liye Flask application import karta hai.
from app.main import app


# Root endpoint verify karne wala test.
def test_home_endpoint():
    # Flask ka test client create karta hai.
    client = app.test_client()

    # Root endpoint ko test request bhejta hai.
    response = client.get("/")

    # Successful HTTP response verify karta hai.
    assert response.status_code == 200


# Health endpoint verify karne wala test.
def test_health_endpoint():
    # Flask test client create karta hai.
    client = app.test_client()

    # Health endpoint ko request bhejta hai.
    response = client.get("/health")

    # Endpoint successful hona verify karta hai.
    assert response.status_code == 200

    # Response body mein expected application status verify karta hai.
    assert response.get_json()["status"] == "UP"