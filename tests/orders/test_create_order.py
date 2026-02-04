import allure
import pytest
from data import ORDER_DATA
from methods.order_methods import OrderMethods


class TestCreateOrder:
    @pytest.mark.parametrize("order_data", ORDER_DATA, ids=[
        "with_black_color",
        "with_grey_color",
        "with_black_and_grey_color",
        "without_color"
    ])
    @allure.title("Тест: Успешное создание заказа")
    def test_create_order_success(self, order_data):
        response = OrderMethods().post_order(order_data)
        assert response.status_code == 201 and 'track' in response.json()
        order_id = response.json().get('track')
        print(f"\nOrder ID: {order_id}")
        OrderMethods().cancel_order(order_id)