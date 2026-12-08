import requests
import random
import string
import allure


# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
@allure.step("Регистрация нового курьера")
def register_new_courier_and_return_login_password():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(
        'https://qa-scooter.praktikum-services.ru/api/v1/courier',
        data=payload
    )

    if response.status_code == 201:
        return login, password, first_name, response

    return None

# генерируем случайные тестовые данные для оформления заказа 
def generate_order_payload():
    rand_num = random.randint(1000, 9999)
    return {"firstName": f"Alyona_{rand_num}",
            "lastName": f"Lisa_{rand_num}",
            "address": f"Pravda, 153 apt. {rand_num}",
            "metroStation": 7,
            "phone": f"+7 999 000 00 {rand_num:02d}",
            "rentTime": 5,
            "deliveryDate": "2026-05-12",
            "comment": f"Dostavka posle 19:00 {rand_num}"
            }