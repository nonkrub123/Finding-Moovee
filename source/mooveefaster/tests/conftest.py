import pytest
from sqlalchemy.orm import Session

from mooveefaster.database import engine


@pytest.fixture
def db():
    """A database session whose changes are always undone after the test."""
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(
            connection, join_transaction_mode="create_savepoint"
        ) as session:
            yield session
        transaction.rollback()
