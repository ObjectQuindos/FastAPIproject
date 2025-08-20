from sqlalchemy import create_engine, text
from starlette import status
from ..main import app
from ..routers.todos import get_db, get_current_user
from ..models import Todos
from .utils import *


app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_read_all_authenticated(test_todo):
    response = client.get('/todos/todos/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'id': 1, 'title': 'Learn to code!', 'description': 'Learn about learning python!',
         'priority': 5, 'complete': False, 'owner_id': 1}

def test_create_todo(test_todo):

    request_data = {
        'title': 'New todo!',
        'description': 'New todo description!',
        'priority': 5,
        'complete': False
    }

    response = client.post('/todos/todos', json=request_data)
    assert response.status_code == status.HTTP_201_CREATED

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 2).first()
    assert model.title == request_data.get('title')
    assert model.description == request_data.get('description')
    assert model.priority == request_data.get('priority')
    assert model.complete == request_data.get('complete')

def test_todo_update_not_found(test_todo):
    request_data = {
        'title': 'Change title!',
        'description': 'New todo description!',
        'priority': 5,
        'complete': False
    }

    response = client.put('/todos/todos/99', json=request_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == { 'detail' : 'Todo not found'}


