
from decimal import Decimal

from app.products import add_product
from app.inventory import (
    calculate_inventory_value,
    check_stock_status,
    generate_inventory_report,
)


def test_calculate_inventory_value():
    result = calculate_inventory_value(2500, 10)

    assert result == Decimal("25000")


def test_calculate_inventory_value_with_decimal():
    result = calculate_inventory_value(
        Decimal("1250.50"),
        4
    )

    assert result == Decimal("5002.00")


def test_check_stock_status_out_of_stock():
    assert check_stock_status(0) == "OUT OF STOCK"


def test_check_stock_status_low_stock():
    assert check_stock_status(10) == "LOW STOCK"


def test_check_stock_status_at_threshold():
    assert check_stock_status(20) == "LOW STOCK"


def test_check_stock_status_in_stock():
    assert check_stock_status(21) == "IN STOCK"


def test_generate_inventory_report(db_session):
    add_product(db_session, "Laptop", 12500, 10)
    add_product(db_session, "Monitor", 2500, 30)
    add_product(db_session, "Keyboard", 800, 0)

    report = generate_inventory_report(db_session)

    assert report["total_products"] == 3
    assert report["total_units"] == 40
    assert report["total_inventory_value"] == Decimal("200000")

    assert len(report["low_stock_products"]) == 2

    low_stock_names = [
        product.name
        for product in report["low_stock_products"]
    ]

    assert "Laptop" in low_stock_names
    assert "Keyboard" in low_stock_names


def test_generate_inventory_report_with_no_products(db_session):
    report = generate_inventory_report(db_session)

    assert report["total_products"] == 0
    assert report["total_units"] == 0
    assert report["total_inventory_value"] == Decimal("0.00")
    assert report["low_stock_products"] == []
