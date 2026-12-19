
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Order, Product


def create_order(
    db: Session,
    customer_name: str,
    product_id: int,
    quantity: int
):
    if not isinstance(customer_name, str) or not customer_name.strip():
        raise ValueError("Customer name cannot be empty")

    if isinstance(product_id, bool) or not isinstance(product_id, int) or product_id <= 0:
        raise ValueError("Product ID must be a positive integer")

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Order quantity must be a whole number")

    if quantity <= 0:
        raise ValueError("Order quantity must be greater than zero")

    try:
        statement = (
            select(Product)
            .where(Product.id == product_id)
            .with_for_update()
        )

        product = db.scalar(statement)

        if product is None:
            raise ValueError("Product not found")

        if product.quantity < quantity:
            raise ValueError("Insufficient stock available")

        unit_price = Decimal(str(product.price))
        total_price = unit_price * quantity

        order = Order(
            customer_name=customer_name.strip(),
            product_id=product.id,
            product_name=product.name,
            quantity=quantity,
            unit_price=unit_price,
            total_price=total_price
        )

        product.quantity -= quantity

        db.add(order)
        db.commit()
        db.refresh(order)

        return order

    except Exception:
        db.rollback()
        raise


def get_all_orders(db: Session):
    statement = select(Order).order_by(Order.id)
    return db.scalars(statement).all()


def get_order(db: Session, order_id: int):
    return db.get(Order, order_id)
