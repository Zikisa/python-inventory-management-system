
from decimal import Decimal

import pytest

from app.products import add_product, get_product
from app.orders import create_order, get_all_orders, get_order


def test_create_order(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    order = create_order(
        db_session,
        "John Smith",
        product.id,
        2
    )

    assert order.id is not None
    assert order.customer_name == "John Smith"
    assert order.product_name == "Laptop"
    assert order.quantity == 2
    assert order.unit_price == Decimal("12500")
    assert order.total_price == Decimal("25000")


def test_create_order_reduces_stock(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    create_order(db_session, "John Smith", product.id, 3)

    updated_product = get_product(db_session, product.id)

    assert updated_product.quantity == 7


def test_create_order_rejects_insufficient_stock(db_session):
    product = add_product(db_session, "Laptop", 12500, 5)

    with pytest.raises(ValueError, match="Insufficient stock available"):
        create_order(db_session, "John Smith", product.id, 10)

    assert get_product(db_session, product.id).quantity == 5
    assert get_all_orders(db_session) == []


def test_create_order_rejects_nonexistent_product(db_session):
    with pytest.raises(ValueError, match="Product not found"):
        create_order(db_session, "John Smith", 999, 1)


def test_create_order_rejects_empty_customer_name(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    with pytest.raises(ValueError, match="Customer name cannot be empty"):
        create_order(db_session, "", product.id, 1)


def test_create_order_rejects_zero_quantity(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    with pytest.raises(ValueError, match="Order quantity must be greater than zero"):
        create_order(db_session, "John Smith", product.id, 0)


def test_create_order_rejects_negative_quantity(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    with pytest.raises(ValueError, match="Order quantity must be greater than zero"):
        create_order(db_session, "John Smith", product.id, -1)


def test_create_order_rejects_invalid_quantity_type(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    with pytest.raises(ValueError, match="Order quantity must be a whole number"):
        create_order(db_session, "John Smith", product.id, 1.5)


def test_create_order_rejects_invalid_product_id(db_session):
    with pytest.raises(ValueError, match="Product ID must be a positive integer"):
        create_order(db_session, "John Smith", -1, 1)


def test_get_all_orders(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    create_order(db_session, "John Smith", product.id, 1)
    create_order(db_session, "Mary Jones", product.id, 2)

    orders = get_all_orders(db_session)

    assert len(orders) == 2
    assert orders[0].customer_name == "John Smith"
    assert orders[1].customer_name == "Mary Jones"


def test_get_order(db_session):
    product = add_product(db_session, "Laptop", 12500, 10)

    created_order = create_order(
        db_session, "John Smith", product.id, 2
    )

    order = get_order(db_session, created_order.id)

    assert order is not None
    assert order.customer_name == "John Smith"


def test_get_nonexistent_order(db_session):
    order = get_order(db_session, 999)

    assert order is None
