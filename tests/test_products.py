
from decimal import Decimal

import pytest

from app.products import (
    add_product,
    get_all_products,
    get_product,
    update_product,
    delete_product,
)


def test_add_product(db_session):
    product = add_product(
        db_session,
        "Laptop",
        12500,
        10
    )

    assert product.id is not None
    assert product.name == "Laptop"
    assert product.price == Decimal("12500")
    assert product.quantity == 10


def test_get_all_products(db_session):
    add_product(db_session, "Laptop", 12500, 10)
    add_product(db_session, "Monitor", 2500, 5)

    products = get_all_products(db_session)

    assert len(products) == 2
    assert products[0].name == "Laptop"
    assert products[1].name == "Monitor"


def test_get_product(db_session):
    created_product = add_product(
        db_session, "Keyboard", 800, 20
    )

    product = get_product(db_session, created_product.id)

    assert product is not None
    assert product.name == "Keyboard"


def test_get_nonexistent_product(db_session):
    product = get_product(db_session, 999)

    assert product is None


def test_update_product(db_session):
    created_product = add_product(
        db_session, "Monitor", 2500, 10
    )

    updated_product = update_product(
        db_session,
        created_product.id,
        name="Gaming Monitor",
        price=2300,
        quantity=15
    )

    assert updated_product.name == "Gaming Monitor"
    assert updated_product.price == Decimal("2300")
    assert updated_product.quantity == 15


def test_update_nonexistent_product(db_session):
    product = update_product(
        db_session, 999, name="Unknown"
    )

    assert product is None


def test_delete_product(db_session):
    product = add_product(
        db_session, "Mouse", 350, 25
    )

    result = delete_product(db_session, product.id)

    assert result is True
    assert get_product(db_session, product.id) is None


def test_delete_nonexistent_product(db_session):
    result = delete_product(db_session, 999)

    assert result is False


def test_add_product_rejects_empty_name(db_session):
    with pytest.raises(ValueError, match="Product name cannot be empty"):
        add_product(db_session, "", 100, 5)


def test_add_product_rejects_zero_price(db_session):
    with pytest.raises(ValueError, match="Price must be greater than zero"):
        add_product(db_session, "Laptop", 0, 5)


def test_add_product_rejects_negative_quantity(db_session):
    with pytest.raises(ValueError, match="Quantity cannot be negative"):
        add_product(db_session, "Laptop", 100, -1)


# Additional product validation tests

@pytest.mark.parametrize("invalid_price", [
    "",
    "abc",
    None,
    "12abc",
    float("nan"),
    float("inf"),
])
def test_add_product_rejects_invalid_price(db_session, invalid_price):
    with pytest.raises(ValueError, match="Invalid product price"):
        add_product(db_session, "Laptop", invalid_price, 5)


def test_add_product_rejects_negative_price(db_session):
    with pytest.raises(ValueError, match="Price must be greater than zero"):
        add_product(db_session, "Laptop", -100, 5)


@pytest.mark.parametrize("invalid_quantity", [
    -1,
    1.5,
    "five",
    True,
])
def test_add_product_rejects_invalid_quantity(db_session, invalid_quantity):
    with pytest.raises(ValueError):
        add_product(db_session, "Laptop", 100, invalid_quantity)


def test_add_product_rejects_non_string_name(db_session):
    with pytest.raises(ValueError, match="Product name cannot be empty"):
        add_product(db_session, 123, 100, 5)


def test_add_product_strips_whitespace_from_name(db_session):
    product = add_product(db_session, "  Laptop  ", 100, 5)

    assert product.name == "Laptop"


def test_update_product_rejects_invalid_price(db_session):
    product = add_product(db_session, "Laptop", 100, 5)

    with pytest.raises(ValueError, match="Invalid product price"):
        update_product(db_session, product.id, price="invalid")

    refreshed_product = get_product(db_session, product.id)
    assert refreshed_product.price == Decimal("100")


def test_update_product_rejects_negative_quantity(db_session):
    product = add_product(db_session, "Laptop", 100, 5)

    with pytest.raises(ValueError, match="Quantity cannot be negative"):
        update_product(db_session, product.id, quantity=-5)

    refreshed_product = get_product(db_session, product.id)
    assert refreshed_product.quantity == 5

