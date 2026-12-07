import pytest
import allure


class TestOrderCreation:
    @pytest.mark.parametrize(
        "created_order",
        [["BLACK"], ["GREY"], ["BLACK", "GREY"], None],
        indirect=True
    )
    @allure.title("Создание заказа с различными вариациями цвета")
    @allure.description("Проверка возможности создания заказа с указанием одного из цветов (BLACK, GREY), "
                        "обоих цветов одновременно или без указания цвета (None). "
                        "Ожидается код ответа 201 и возвращение валидного номера трека (track).")
    def test_create_order_with_color_variations(self, created_order):
        response = created_order["response"]
        track = created_order["track"]
        assert response.status_code == 201, f"Ожидался статус 201, получен {response.status_code}. Ответ: {response.text}"
        assert "track" in response.json(), "В ответе отсутствует поле 'track'"
        assert track is not None