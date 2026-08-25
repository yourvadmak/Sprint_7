import allure
import pytest

from utils import create_courier, get_random_courier_credentials


@allure.feature("Создание курьера")
class TestCourierCreation:

    @allure.story("Успешное создание курьера")
    def test_create_courier_with_valid_data_returns_201(self, courier_credentials):
        response = create_courier(courier_credentials)
        assert response.status_code == 201

    @allure.story("Успешное создание курьера")
    def test_create_courier_with_valid_data_returns_ok_true(self, courier_credentials):
        response = create_courier(courier_credentials)
        assert response.json() == {"ok": True}

    @allure.story("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_with_duplicate_login_returns_409(self, created_courier):
        response = create_courier(created_courier)
        assert response.status_code == 409

    @allure.story("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_with_duplicate_login_returns_error_message(self, created_courier):
        response = create_courier(created_courier)
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.story("Нужны все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field_returns_400(self, missing_field):
        credentials = get_random_courier_credentials()
        del credentials[missing_field]

        response = create_courier(credentials)
        assert response.status_code == 400

    @allure.story("Нужны все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field_returns_error_message(self, missing_field):
        credentials = get_random_courier_credentials()
        del credentials[missing_field]

        response = create_courier(credentials)
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"