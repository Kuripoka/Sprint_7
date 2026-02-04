RESPONSE_COURIER_CREATE_OK = {"ok": True}

INVALID_COURIER_DATA = {
    "without_login": {
        "password": "password123",
        "firstName": "Ivan"
    },
    "without_password": {
        "login": "courier_no_pwd_12345",
        "firstName": "Ivan"
    }
}

INVALID_LOGIN_DATA = {
    "without_login": {
        "login": "",
        "password": "password123"
    },
    "without_password": {
        "login": "courier_test_12345",
        "password": ""
    }
}

STATIC_ORDER_DATA = {
    "firstName": "Ivan",
    "lastName": "Petrov",
    "address": "Moscow",
    "metroStation": 1,
    "phone": "+79999999999",
    "rentTime": 5,
    "deliveryDate": "2024-02-05",
    "comment": "test"
}

COLORS_ORDER_DATA = [
    ["BLACK"],
    ["GREY"],
    ["BLACK", "GREY"],
    []
]

ORDER_DATA = [
    {**STATIC_ORDER_DATA, "color": color}
    for color in COLORS_ORDER_DATA
]