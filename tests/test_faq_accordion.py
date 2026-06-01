import pytest
import allure
from pages.main_page import MainPage
from data.test_data import EXPECTED_FAQ_TEXTS


@allure.title('Тест страницы с аккордеоном')
@allure.feature('FAQ Accordion')
@allure.story('Проверка выпадающего списка "Вопросы о важном"')
class TestFAQAccordion:

    @allure.title('Проверка текста ответа для вопроса №{question_number}')
    @pytest.mark.parametrize("question_number", EXPECTED_FAQ_TEXTS.keys())
    def test_faq_accordion_items(self, driver, question_number):

        main_page = MainPage(driver)

        with allure.step(f"Открываем главную страницу"):
           main_page.open()

        with allure.step(f"Раскрываем вопрос №{question_number}"):
            main_page.expand_faq_item(question_number)


        with allure.step(f"Проверяем текст ответа для вопроса №{question_number}"):
            text_on_page = main_page.get_faq_text(question_number)
            expected_text = EXPECTED_FAQ_TEXTS[question_number]


            assert text_on_page == expected_text, f"Текст ответа №{question_number}неверный. Ожидалось: '{expected_text}', получено: '{text_on_page}'"


