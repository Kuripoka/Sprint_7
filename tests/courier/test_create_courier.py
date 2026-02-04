import pytest
import allure
import data
from methods.courier_methods import CourierMethods
from helpers import generate_courier_data
from data import RESPONSE_COURIER_CREATE_OK


class TestCreateCourier:
    @allure.title("Тест: Успешное создание курьера")
    def test_create_courier_success(self):
        courier_data = generate_courier_data()
        response = CourierMethods().create_courier(courier_data)
        assert response.status_code == 201 and response.json() == RESPONSE_COURIER_CREATE_OK
        login_response = CourierMethods().login_courier(
            courier_data.get('login'),
            courier_data.get('password'))
        courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        CourierMethods().delete_courier(courier_id)
    
    @allure.title("Тест: Невозможно создать дубликат курьера")
    def test_cannot_create_duplicate_courier(self):
        courier_data = generate_courier_data()
        CourierMethods().create_courier(courier_data)
        response = CourierMethods().create_courier(courier_data)
        assert response.status_code == 409 and response.json().get('message') == "Этот логин уже используется. Попробуйте другой."
        login_response = CourierMethods().login_courier(
            courier_data.get('login'),
            courier_data.get('password'))
        courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
        CourierMethods().delete_courier(courier_id)
    
    @pytest.mark.parametrize("invalid_courier", list(data.INVALID_COURIER_DATA.values()))
    @allure.title("Тест: Ошибка при создании курьера без обязательного поля")
    def test_create_courier_missing_required_field(self, invalid_courier):
        response = CourierMethods().create_courier(invalid_courier)
        assert response.status_code == 400 and response.json().get('message') == "Недостаточно данных для создания учетной записи"