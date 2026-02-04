import pytest
import allure
import data
from methods.courier_methods import CourierMethods
from helpers import generate_courier_data


class TestCourierLogin:
    @allure.title("Тест: Курьер может авторизоваться")
    def test_courier_can_authorize(self, create_and_delete_courier):
        courier_prep = create_and_delete_courier
        assert courier_prep['login_response'].status_code == 200 and 'id' in courier_prep['login_response'].json()

    @pytest.mark.parametrize("invalid_login", list(data.INVALID_LOGIN_DATA.values()))
    @allure.title("Тест: При логине обязательны все поля")
    def test_login_requires_all_fields(self, invalid_login):
        response = CourierMethods().login_courier(
            invalid_login.get('login'),
            invalid_login.get('password'))
        assert response.status_code == 400 and response.json().get('message') == "Недостаточно данных для входа"

    @pytest.mark.parametrize("wrong_field", ["wrong_login", "wrong_password"])
    @allure.title("Тест: Ошибка при неверных учётных данных")
    def test_login_with_wrong_credentials(self, create_and_delete_courier, wrong_field):
        courier_prep = create_and_delete_courier
        if wrong_field == "wrong_login":
            wrong_login = courier_prep.get('login') + "0"
            wrong_password = courier_prep.get('password')
        else:
            wrong_login = courier_prep.get('login')
            wrong_password = courier_prep.get('password') + "0"
        login_response = CourierMethods().login_courier(wrong_login, wrong_password)
        assert login_response.status_code == 404 and login_response.json().get('message') == "Учетная запись не найдена"