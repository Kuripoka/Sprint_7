import requests
import allure
import json
from urls import BASE_URL, COURIERS_URL
from helpers import generate_courier_data

class CourierMethods:
    def __init__(self):
        self.headers = {
            'Authorization': ''
        }

    @allure.step ("Создать курьера")
    def create_courier(self, params):
        if params is None:
            params = generate_courier_data()
        response = requests.post(
            f'{BASE_URL}{COURIERS_URL}', data=params)
        return response
    
    @allure.step ("Логин курьера")
    def login_courier(self, login, password):
        payload = {
            'login': login,
            'password': password
        }
        response = requests.post(f'{BASE_URL}{COURIERS_URL}login', data=payload)
        return response
    
    @allure.step ("Удаление курьера")
    def delete_courier(self, courier_id):
        response = requests.delete(f'{BASE_URL}{COURIERS_URL}{courier_id}')
        return response
    
    @allure.step ("Получить данные курьера")
    def get_courier(self, name, lastname):
        response = requests.get(f'{BASE_URL}{COURIERS_URL}id', data={
            'name': name, 'lastname': lastname
        })
        return response