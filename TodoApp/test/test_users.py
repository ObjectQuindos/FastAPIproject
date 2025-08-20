from starlette import status
from .utils import *
from ..routers.admin import get_db, get_current_user
from ..routers.users import user_dependency

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get("/user")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username'] == 'David_lopez'

#def test_change_password_success(test_user):
#    response = client.put("/user/password", json={ "password" : "testpassword",
#                                                   "new_password": "newpassword"})
#    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_change_phone_number_success(test_user):
    response = client.put("/user/phone_number/234567876")
    assert response.status_code == status.HTTP_204_NO_CONTENT
