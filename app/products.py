
from decimal import Decimal, InvalidOperation

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Product


def validate_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Product name cannot be empty")

    return name.strip()


def validate_price(price):
    try:
        validated_price = Decimal(str(price))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Invalid product price")

    if not validated_price.is_finite():
        raise ValueError("Invalid product price")

    if validated_price <= 0:
        raise ValueError("Price must be greater than zero")

    return validated_price


def validate_quantity(quantity):
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be a whole number")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    return quantity


def add_product(
    db: Session,
    name: str,
    price,
    quantity: int
):
    name = validate_name(name)
    price = validate_price(price)
    quantity = validate_quantity(quantity)

    try:
        product = Product(
            name=name,
            price=price,
            quantity=quantity
        )

        db.add(product)
        db.commit()
        db.refresh(product)

        return product

    except Exception:
        db.rollback()
        raise


def get_all_products(db: Session):
    statement = select(Product).order_by(Product.id)
    return db.scalars(statement).all()


def get_product(db: Session, product_id: int):
    return db.get(Product, product_id)


def update_product(
    db: Session,
    product_id: int,
    name=None,
    price=None,
    quantity=None
):
    product = get_product(db, product_id)

    if product is None:
        return None

    try:
        if name is not None:
            product.name = validate_name(name)

        if price is not None:
            product.price = validate_price(price)

        if quantity is not None:
            product.quantity = validate_quantity(quantity)

        db.commit()
        db.refresh(product)

        return product

    except Exception:
        db.rollback()
        raise


def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)

    if product is None:
        return False

    if product.orders:
        raise ValueError(
            "Cannot delete a product that has existing orders"
        )

    try:
        db.delete(product)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise


