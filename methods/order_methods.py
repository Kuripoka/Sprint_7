import requests
import allure
from urls import BASE_URL, ORDERS_URL


class OrderMethods:

    @allure.step("Создание заказа")
    def post_order(self, order_data):
        response = requests.post(f'{BASE_URL}{ORDERS_URL}', json=order_data)
        return response
    
    @allure.step("Отмена заказа")
    def cancel_order(self, order_id):
        response = requests.put(
            f'{BASE_URL}{ORDERS_URL}cancel',
            params={"track": order_id}
        )
        return response
    
    @allure.step("Получение всех заказов")
    def get_orders(self):
        response = requests.get(f'{BASE_URL}{ORDERS_URL}')
        return response