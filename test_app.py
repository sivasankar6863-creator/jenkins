
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_products():
    client = app.test_client()
    response = client.get("/")
    assert b"Laptop" in response.data

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200

def test_add_to_cart():
    client = app.test_client()
    response = client.post("/add/1")
    assert response.status_code == 302

def test_checkout_empty_cart():
    client = app.test_client()
    response = client.get("/checkout")
    assert response.status_code == 302
