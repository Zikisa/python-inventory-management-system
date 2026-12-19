# StockFlow - Inventory & Order Management System

StockFlow is a Python-based inventory and order management application designed to help businesses manage products, monitor stock levels, process customer orders, and track inventory value.

The project demonstrates practical Python backend development using FastAPI, PostgreSQL, SQLAlchemy, and automated testing.

## Features

- **Product Management:** Create, view, update, and delete products.
- **Inventory Management:** Monitor stock quantities and inventory value.
- **Stock Monitoring:** Identify out-of-stock and low-stock products.
- **Order Management:** Create customer orders and calculate order totals.
- **Automatic Stock Updates:** Reduce available inventory when orders are processed.
- **REST API:** Access application functionality through FastAPI endpoints.
- **Input Validation:** Validate product and order information using Pydantic.
- **Automated Testing:** Test business logic and API functionality using pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Pytest | Automated testing |
| HTTPX | API testing |
| Docker | PostgreSQL containerisation |
| Git | Version control |

## Project Structure

```text
python-inventory-management-system/
|
|-- app/
|   |-- __init__.py
|   |-- main.py
|   |-- api.py
|   |-- database.py
|   |-- models.py
|   |-- schemas.py
|   |-- products.py
|   |-- orders.py
|   |-- inventory.py
|
|-- tests/
|   |-- __init__.py
|   |-- conftest.py
|   |-- test_api.py
|   |-- test_products.py
|   |-- test_orders.py
|   |-- test_inventory.py
|
|-- data/
|-- docs/
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Zikisa/python-inventory-management-system.git
cd python-inventory-management-system
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `stockflow_db`.

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5433/stockflow_db
```

Replace `USERNAME` and `PASSWORD` with your PostgreSQL credentials.

### 5. Run the API

```bash
uvicorn app.api:app --reload
```

API address:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/api/health` | API health check |
| GET | `/api/products` | Retrieve all products |
| POST | `/api/products` | Create a product |
| GET | `/api/products/{product_id}` | Retrieve one product |
| PATCH | `/api/products/{product_id}` | Update a product |
| DELETE | `/api/products/{product_id}` | Delete a product |
| GET | `/api/orders` | Retrieve all orders |
| POST | `/api/orders` | Create an order |
| GET | `/api/orders/{order_id}` | Retrieve one order |
| GET | `/api/inventory/report` | Generate inventory report |

## Example API Request

Create a product:

```json
{
    "name": "Keyboard",
    "price": 750.00,
    "quantity": 25
}
```

## Running Automated Tests

Run the complete test suite:

```bash
pytest -v
```

Latest test results:

```text
60 passed in 44.11s
```

Tests cover product CRUD operations, order processing, inventory calculations, stock validation, REST API endpoints, and invalid input handling.

## Key Learning Outcomes

- Python application development.
- REST API design and development.
- Relational database design.
- PostgreSQL database integration.
- SQLAlchemy ORM.
- Data validation and error handling.
- Automated testing.
- Database transactions and stock management.

## Project Status

**Current status:** Core application and REST API implemented, with 60 automated tests passing.

Future improvements may include user authentication, role-based access control, API pagination, database migrations, and deployment.

---

**StockFlow - Built with Python, FastAPI and PostgreSQL.**