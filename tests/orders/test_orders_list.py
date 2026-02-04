import allure
import pytest
from data import ORDER_DATA
from methods.order_methods import OrderMethods

class TestOrdersList:
    @allure.title("Тест: Получение списка заказов")
    def test_orders_list(self):
        response = OrderMethods().get_orders()
        assert response.status_code == 200 and isinstance(response.json().get('orders'), list)