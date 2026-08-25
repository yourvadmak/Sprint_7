import allure

from utils import get_orders_list


@allure.feature("Список заказов")
class TestOrderList:

    @allure.story("Получение списка заказов")
    def test_get_orders_list_returns_200(self):
        response = get_orders_list()
        assert response.status_code == 200

    @allure.story("Получение списка заказов")
    def test_get_orders_list_returns_orders(self):
        response = get_orders_list()
        assert "orders" in response.json()
        