
from decimal import Decimal

from sqlalchemy.orm import Session

from app.products import get_all_products


LOW_STOCK_THRESHOLD = 20


def calculate_inventory_value(price, quantity):
    return Decimal(str(price)) * quantity


def check_stock_status(quantity):
    if quantity == 0:
        return "OUT OF STOCK"
    elif quantity <= LOW_STOCK_THRESHOLD:
        return "LOW STOCK"
    else:
        return "IN STOCK"


def generate_inventory_report(db: Session):
    products = get_all_products(db)

    total_products = len(products)
    total_units = sum(product.quantity for product in products)

    total_inventory_value = sum(
        (
            calculate_inventory_value(
                product.price,
                product.quantity
            )
            for product in products
        ),
        Decimal("0.00")
    )

    low_stock_products = [
        product for product in products
        if product.quantity <= LOW_STOCK_THRESHOLD
    ]

    report = {
        "total_products": total_products,
        "total_units": total_units,
        "total_inventory_value": total_inventory_value,
        "low_stock_products": low_stock_products
    }

    print("\n========== STOCKFLOW INVENTORY REPORT ==========")

    for product in products:
        stock_value = calculate_inventory_value(
            product.price,
            product.quantity
        )

        status = check_stock_status(product.quantity)

        print(f"\nProduct ID: {product.id}")
        print(f"Product: {product.name}")
        print(f"Unit Price: R{product.price:,.2f}")
        print(f"Quantity: {product.quantity}")
        print(f"Stock Value: R{stock_value:,.2f}")
        print(f"Status: {status}")

    print("\n--------------- SUMMARY ----------------")
    print(f"Total Products: {total_products}")
    print(f"Total Units: {total_units}")
    print(f"Total Inventory Value: R{total_inventory_value:,.2f}")
    print(f"Low Stock Products: {len(low_stock_products)}")

    return report
