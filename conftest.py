import pytest
from methods.courier_methods import CourierMethods
from helpers import generate_courier_data

@pytest.fixture()
def create_and_delete_courier():
    courier_data = generate_courier_data()
    CourierMethods().create_courier(courier_data)
    login_response = CourierMethods().login_courier(
        courier_data.get('login'),
        courier_data.get('password'))
    courier_id = login_response.json().get('id') if login_response.status_code == 200 else None
    yield {
        'login': courier_data.get('login'),
        'password': courier_data.get('password'),
        'id': courier_id
    }
    CourierMethods().delete_courier(courier_id)

@pytest.fixture()
def auto_cleanup_courier():
    storage = {}
    def cleanup(courier_id):
        storage['id'] = courier_id
    yield cleanup
    if storage.get('id'):
        CourierMethods().delete_courier(storage['id'])