
from decimal import Decimal, InvalidOperation

from app.database import SessionLocal
from app.products import (
    add_product,
    get_all_products,
    get_product,
    update_product,
    delete_product,
)
from app.inventory import generate_inventory_report
from app.orders import (
    create_order,
    get_all_orders,
    get_order,
)


def display_products(db):
    products = get_all_products(db)

    print("\n========== PRODUCTS ==========")

    if not products:
        print("No products found.")
        return

    for product in products:
        print(
            f"ID: {product.id} | "
            f"Name: {product.name} | "
            f"Price: R{product.price:,.2f} | "
            f"Quantity: {product.quantity}"
        )


def handle_add_product(db):
    name = input("Product name: ")
    price = Decimal(input("Product price: "))
    quantity = int(input("Product quantity: "))

    product = add_product(db, name, price, quantity)

    print(f"Product created successfully. ID: {product.id}")


def handle_update_product(db):
    product_id = int(input("Product ID: "))

    product = get_product(db, product_id)

    if product is None:
        print("Product not found.")
        return

    print("Leave a field blank to keep its current value.")

    name = input(f"New name [{product.name}]: ").strip()
    price_input = input(f"New price [{product.price}]: ").strip()
    quantity_input = input(
        f"New quantity [{product.quantity}]: "
    ).strip()

    updated = update_product(
        db,
        product_id,
        name=name if name else None,
        price=Decimal(price_input) if price_input else None,
        quantity=int(quantity_input) if quantity_input else None
    )

    print("Product updated successfully:", updated)


def handle_delete_product(db):
    product_id = int(input("Product ID: "))

    if delete_product(db, product_id):
        print("Product deleted successfully.")
    else:
        print("Product not found.")


def handle_create_order(db):
    customer_name = input("Customer name: ")
    product_id = int(input("Product ID: "))
    quantity = int(input("Order quantity: "))

    order = create_order(
        db,
        customer_name,
        product_id,
        quantity
    )

    print("\nOrder created successfully!")
    print(f"Order ID: {order.id}")
    print(f"Customer: {order.customer_name}")
    print(f"Product: {order.product_name}")
    print(f"Quantity: {order.quantity}")
    print(f"Total: R{order.total_price:,.2f}")


def display_orders(db):
    orders = get_all_orders(db)

    print("\n========== CUSTOMER ORDERS ==========")

    if not orders:
        print("No orders found.")
        return

    for order in orders:
        print(
            f"Order ID: {order.id} | "
            f"Customer: {order.customer_name} | "
            f"Product: {order.product_name} | "
            f"Quantity: {order.quantity} | "
            f"Total: R{order.total_price:,.2f}"
        )


def main():
    print("\n================================")
    print("       STOCKFLOW SYSTEM")
    print("================================")

    while True:
        print("\n1. View all products")
        print("2. Add product")
        print("3. Update product")
        print("4. Delete product")
        print("5. View inventory report")
        print("6. Create customer order")
        print("7. View all orders")
        print("0. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "0":
            print("Thank you for using StockFlow.")
            break

        db = SessionLocal()

        try:
            if choice == "1":
                display_products(db)

            elif choice == "2":
                handle_add_product(db)

            elif choice == "3":
                handle_update_product(db)

            elif choice == "4":
                handle_delete_product(db)

            elif choice == "5":
                generate_inventory_report(db)

            elif choice == "6":
                handle_create_order(db)

            elif choice == "7":
                display_orders(db)

            else:
                print("Invalid option. Please try again.")

        except (ValueError, InvalidOperation) as error:
            db.rollback()
            print(f"Error: {error}")

        except Exception as error:
            db.rollback()
            print(f"Unexpected error: {error}")

        finally:
            db.close()


if __name__ == "__main__":
    main()
