import pytest

from fastapi.testclient import TestClient

from app.api import app
from app.database import get_db

def test_health_endpoint(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_product(client):
    response = client.post(
        "/api/products",
        json={"name": "API Laptop", "price": 12500.00, "quantity": 10}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "API Laptop"
    assert response.json()["price"] == "12500.00"
    assert response.json()["quantity"] == 10


def test_list_products(client):
    client.post(
        "/api/products",
        json={"name": "Keyboard", "price": 750.00, "quantity": 20}
    )

    response = client.get("/api/products")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_create_order(client):
    product = client.post(
        "/api/products",
        json={"name": "Order Laptop", "price": 10000.00, "quantity": 10}
    ).json()

    response = client.post(
        "/api/orders",
        json={
            "customer_name": "John Smith",
            "product_id": product["id"],
            "quantity": 2
        }
    )

    assert response.status_code == 201
    assert response.json()["total_price"] == "20000.00"


def test_order_reduces_product_stock(client):
    product = client.post(
        "/api/products",
        json={"name": "Stock Laptop", "price": 10000.00, "quantity": 10}
    ).json()

    client.post(
        "/api/orders",
        json={
            "customer_name": "Jane Smith",
            "product_id": product["id"],
            "quantity": 3
        }
    )

    response = client.get(f"/api/products/{product['id']}")

    assert response.json()["quantity"] == 7


def test_order_rejects_insufficient_stock(client):
    product = client.post(
        "/api/products",
        json={"name": "Limited Stock", "price": 500.00, "quantity": 2}
    ).json()

    response = client.post(
        "/api/orders",
        json={
            "customer_name": "John Smith",
            "product_id": product["id"],
            "quantity": 5
        }
    )

    assert response.status_code == 400
    assert "Insufficient stock" in response.json()["detail"]


def test_get_single_product(client):
    product = client.post(
        "/api/products",
        json={"name": "Gaming Mouse", "price": 650.00, "quantity": 15}
    ).json()

    response = client.get(f"/api/products/{product['id']}")

    assert response.status_code == 200
    assert response.json()["name"] == "Gaming Mouse"


def test_get_nonexistent_product(client):
    response = client.get("/api/products/99999")

    assert response.status_code == 404


def test_update_product(client):
    product = client.post(
        "/api/products",
        json={"name": "Office Keyboard", "price": 500.00, "quantity": 10}
    ).json()

    response = client.patch(
        f"/api/products/{product['id']}",
        json={
            "name": "Mechanical Keyboard",
            "price": 850.00,
            "quantity": 20
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Mechanical Keyboard"
    assert response.json()["price"] == "850.00"
    assert response.json()["quantity"] == 20


def test_delete_product(client):
    product = client.post(
        "/api/products",
        json={"name": "Temporary Product", "price": 100.00, "quantity": 5}
    ).json()

    response = client.delete(f"/api/products/{product['id']}")

    assert response.status_code == 204

    deleted = client.get(f"/api/products/{product['id']}")
    assert deleted.status_code == 404


def test_create_product_rejects_empty_name(client):
    response = client.post(
        "/api/products",
        json={"name": "", "price": 100.00, "quantity": 5}
    )

    assert response.status_code == 422


def test_create_product_rejects_negative_price(client):
    response = client.post(
        "/api/products",
        json={"name": "Invalid Product", "price": -100.00, "quantity": 5}
    )

    assert response.status_code == 422


def test_create_product_rejects_negative_quantity(client):
    response = client.post(
        "/api/products",
        json={"name": "Invalid Product", "price": 100.00, "quantity": -5}
    )

    assert response.status_code == 422


def test_create_order_rejects_zero_quantity(client):
    response = client.post(
        "/api/orders",
        json={
            "customer_name": "John Smith",
            "product_id": 1,
            "quantity": 0
        }
    )

    assert response.status_code == 422
