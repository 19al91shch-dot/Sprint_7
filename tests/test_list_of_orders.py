import allure
import pytest
from api_methods.order_methods import OrderMethods


class TestListOfOrders:
    @allure.title("Успешное получение списка заказов и проверка структуры ответа")
    @allure.description("Проверка того, что запрос на получение списка заказов без параметров "
                        "возвращает код ответа 200, а в теле ответа присутствуют ключевое поле 'orders' со значением типа list, но через раз тесты падают, т.к. со стороны сервиса приходит код 504 Gateway Timeout.")
    def test_get_order_list_main_structure(self, created_order):
        response = OrderMethods.get_order_list()
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)

    @pytest.mark.parametrize("limit,page", [(5, 0), (10, 1), (30, 0)])
    @allure.title("Получение списка заказов с параметрами  постраничной выдачи заказов (limit, page)")
    @allure.description("Проверка корректной работы постраничной выдачи заказов и ограничения количества возвращаемых элементов. "
                        "Ожидается код ответа 200, а количество элементов в списке 'orders' не должно превышать переданный limit, но через раз со стороны сервиса приходит код 504 Gateway Timeout")
    def test_get_order_list_with_pagination(self, limit, page):
        params = {"limit" : limit, "page" : page}
        response = OrderMethods.get_order_list(params=params)

        print("URL:", response.request.url)
        print("Статус:", response.status_code)
        print("Ответ:", response.text)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert len(response.json()["orders"]) <= limit