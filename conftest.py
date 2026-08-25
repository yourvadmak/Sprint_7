import pytest

from utils import (
    create_courier,
    delete_courier,
    get_random_courier_credentials,
    login_courier,
    register_new_courier_and_return_login_password,
)


@pytest.fixture
def courier_credentials():
    credentials = get_random_courier_credentials()
    yield credentials
    login_response = login_courier(credentials)
    if login_response.status_code == 200:
        delete_courier(login_response.json()["id"])


@pytest.fixture
def created_courier():
    login, password, first_name = register_new_courier_and_return_login_password()
    credentials = {"login": login, "password": password, "firstName": first_name}
    yield credentials
    login_response = login_courier(credentials)
    if login_response.status_code == 200:
        delete_courier(login_response.json()["id"])
        