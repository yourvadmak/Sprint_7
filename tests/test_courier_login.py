import allure
import pytest

from utils import get_random_courier_credentials, login_courier


@allure.feature("Логин курьера")
class TestCourierLogin:

    @allure.story("Успешная авторизация")
    def test_login_with_valid_credentials_returns_200(self, created_courier):
        response = login_courier(created_courier)
        assert response.status_code == 200

    @allure.story("Успешная авторизация")
    def test_login_with_valid_credentials_returns_id(self, created_courier):
        response = login_courier(created_courier)
        assert response.json()["id"] is not None

    @allure.story("Нужны все обязательные поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_without_required_field_returns_400(self, created_courier, missing_field):
        credentials = created_courier.copy()
        del credentials[missing_field]

        response = login_courier(credentials)
        assert response.status_code == 400

    @allure.story("Неверный логин или пароль")
    def test_login_with_wrong_password_returns_404(self, created_courier):
        credentials = created_courier.copy()
        credentials["password"] = "wrong_password"

        response = login_courier(credentials)
        assert response.status_code == 404

    @allure.story("Несуществующий пользователь")
    def test_login_with_nonexistent_user_returns_404(self):
        credentials = get_random_courier_credentials()
        response = login_courier(credentials)
        assert response.status_code == 404
        