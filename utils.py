import random
import string

import requests

from constants import COURIER_URL, COURIER_LOGIN_URL, ORDERS_URL


def register_new_courier_and_return_login_password():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(COURIER_URL, data=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def get_random_courier_credentials():
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }


def create_courier(credentials):
    return requests.post(COURIER_URL, data=credentials)


def login_courier(credentials):
    login_data = {key: value for key, value in credentials.items() if key in ("login", "password")}
    return requests.post(COURIER_LOGIN_URL, data=login_data)


def delete_courier(courier_id):
    return requests.delete(f"{COURIER_URL}/{courier_id}")


def get_random_order_payload(color=None):
    payload = {
        "firstName": generate_random_string(),
        "lastName": generate_random_string(),
        "address": generate_random_string(15),
        "metroStation": "4",
        "phone": "+7" + "".join(random.choice(string.digits) for _ in range(10)),
        "rentTime": random.randint(1, 7),
        "deliveryDate": "2026-08-25",
        "comment": generate_random_string(20),
    }
    if color is not None:
        payload["color"] = color
    return payload


def create_order(payload):
    return requests.post(ORDERS_URL, json=payload)


def get_orders_list():
    return requests.get(ORDERS_URL)
