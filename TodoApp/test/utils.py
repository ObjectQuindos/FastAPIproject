from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from ..database import Base
from ..models import Todos, Users
from starlette.testclient import TestClient
from ..main import app
import pytest
from ..routers.auth import bcrypt_context

SQLALCHEMY_DATABASE_URL = 'sqlite:///./testdb.db'
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False}, poolclass=StaticPool)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_current_user():
    return { 'username' : 'David_lopez', 'user_id' : 1, 'user_role' : 'admin' }

client = TestClient(app)

@pytest.fixture
def test_todo():

    todo = Todos(
        title='Learn to code!',
        description='Learn about learning python!',
        priority=5,
        complete=False,
        owner_id=1
    )

    db = TestingSessionLocal()
    db.add(todo)
    db.commit()

    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()

@pytest.fixture
def test_user():

    user = Users(
        username = 'David_lopez',
        email = '<EMAIL>',
        first_name = 'David',
        last_name = 'Lopez',
        hashed_password=bcrypt_context.hash('testpassword'),
        role = 'admin',
        phone_number = '+555555555'
    )

    db = TestingSessionLocal()
    db.add(user)
    db.commit()

    yield user
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()