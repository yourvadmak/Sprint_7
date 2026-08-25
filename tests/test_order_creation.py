import allure
import pytest

from utils import create_order, get_random_order_payload


@allure.feature("Создание заказа")
class TestOrderCreation:

    @allure.story("Заказ создаётся с разными вариантами цвета")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_color_returns_201(self, color):
        payload = get_random_order_payload(color)
        response = create_order(payload)
        assert response.status_code == 201

    @allure.story("Заказ создаётся с разными вариантами цвета")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_color_returns_track(self, color):
        payload = get_random_order_payload(color)
        response = create_order(payload)
        assert "track" in response.json()
        