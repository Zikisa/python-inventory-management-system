
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.products import (
    add_product,
    get_all_products,
    get_product,
    update_product,
    delete_product,
)
from app.orders import (
    create_order,
    get_all_orders,
    get_order,
)
from app.inventory import generate_inventory_report
from app.schemas import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
    OrderCreate,
    OrderResponse,
    InventoryReportResponse,
)


app = FastAPI(
    title="StockFlow API",
    description="Inventory and Order Management REST API",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Welcome to the StockFlow API"}


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


# -------------------------
# PRODUCT ENDPOINTS
# -------------------------

@app.get("/api/products", response_model=list[ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return get_all_products(db)


@app.post(
    "/api/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
):
    try:
        return add_product(
            db,
            product.name,
            product.price,
            product.quantity,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/api/products/{product_id}", response_model=ProductResponse)
def retrieve_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    product = get_product(db, product_id)

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product


@app.patch("/api/products/{product_id}", response_model=ProductResponse)
def modify_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
):
    try:
        updated_product = update_product(
            db,
            product_id,
            **product.model_dump(exclude_unset=True),
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if updated_product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return updated_product


@app.delete(
    "/api/products/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def remove_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    try:
        deleted = delete_product(db, product_id)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")


# -------------------------
# ORDER ENDPOINTS
# -------------------------

@app.get("/api/orders", response_model=list[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    return get_all_orders(db)


@app.post(
    "/api/orders",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
def place_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
):
    try:
        return create_order(
            db,
            order.customer_name,
            order.product_id,
            order.quantity,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/api/orders/{order_id}", response_model=OrderResponse)
def retrieve_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    order = get_order(db, order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return order


# -------------------------
# INVENTORY ENDPOINT
# -------------------------

@app.get(
    "/api/inventory/report",
    response_model=InventoryReportResponse,
)
def inventory_report(db: Session = Depends(get_db)):
    return generate_inventory_report(db)
