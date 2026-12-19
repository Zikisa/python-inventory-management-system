
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.api import app
from app import models


TEST_DATABASE_URL = (
    "postgresql+psycopg://datajobs:StockFlowDev2026!@localhost:5433/stockflow_test_db"
)

test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db_session():
    db = TestingSessionLocal()

    # Start each test with empty tables.
    db.execute(text("TRUNCATE TABLE orders, products RESTART IDENTITY CASCADE"))
    db.commit()

    try:
        yield db
    finally:
        db.rollback()

        # Clean up after each test.
        db.execute(text("TRUNCATE TABLE orders, products RESTART IDENTITY CASCADE"))
        db.commit()
        db.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()