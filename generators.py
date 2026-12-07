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
# создаём список, чтобы метод мог его вернуть 
    login_pass = []
 # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
 # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

# отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

# если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)
# возвращаем список
    return login_pass 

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