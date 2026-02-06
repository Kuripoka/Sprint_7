import pytest
import allure
import data
from methods.courier_methods import CourierMethods
from helpers import generate_courier_data
from data import ERROR_LOGIN_MISSING_FIELDS, ERROR_COURIER_NOT_FOUND


class TestCourierLogin:
    @allure.title("Тест: Курьер может авторизоваться")
    def test_courier_can_authorize(self, create_and_delete_courier):
        courier_prep = create_and_delete_courier
        response = CourierMethods().login_courier(
            courier_prep.get('login'),
            courier_prep.get('password'))
        assert response.status_code == 200 and 'id' in response.json()

    @pytest.mark.parametrize("invalid_login", list(data.INVALID_LOGIN_DATA.values()))
    @allure.title("Тест: При авторизации обязательны все поля")
    def test_login_requires_all_fields(self, invalid_login):
        response = CourierMethods().login_courier(
            invalid_login.get('login'),
            invalid_login.get('password'))
        assert response.status_code == 400 and response.json().get('message') == data.ERROR_LOGIN_MISSING_FIELDS

    @allure.title("Тест: Ошибка при авторизации с неверным логином")
    def test_login_with_wrong_login(self, create_and_delete_courier):
        courier_prep = create_and_delete_courier
        wrong_login = courier_prep.get('login') + "0"
        response = CourierMethods().login_courier(wrong_login, courier_prep.get('password'))
        assert response.status_code == 404 and response.json().get('message') == data.ERROR_COURIER_NOT_FOUND

    @allure.title("Тест: Ошибка при авторизации с неверным паролем")
    def test_login_with_wrong_password(self, create_and_delete_courier):
        courier_prep = create_and_delete_courier
        wrong_password = courier_prep.get('password') + "0"
        response = CourierMethods().login_courier(courier_prep.get('login'), wrong_password)
        assert response.status_code == 404 and response.json().get('message') == data.ERROR_COURIER_NOT_FOUND