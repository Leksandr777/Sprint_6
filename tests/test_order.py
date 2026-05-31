import pytest
import allure
from pages.main_page import MainPage
from data.test_data import DATA_FOR_ORDER
from selenium.webdriver.support import expected_conditions as EC

@allure.feature('Тест заказов')
@allure.story('Проверка полного флоу заказа самоката"')
class TestOrder:

    @pytest.mark.parametrize("order_data", DATA_FOR_ORDER)
    def test_order(self, driver, order_data):

        main_page = MainPage(driver)
        button_location = order_data["button_location"]


        with allure.step("Открываем главную страницу"):
            main_page.open()

        with allure.step(f"Нажимаем кнопку «Заказать» ({button_location})"):
            main_page.click_order_button(button_location)

        with allure.step("Заполняем форму заказа и подтверждаем"):
           main_page.fill_order(order_data)


        with allure.step("Проверяем появление сообщения «Заказ оформлен»"):
            success = main_page.is_order_success_message_displayed()

            assert success, (f"Сообщение «Заказ оформлен» не появилось после завершения заказа. ")

        with allure.step("Подтверждаем заказ"):
            main_page.click_view_status_button()
            main_page.wait.until(EC.invisibility_of_element_located(main_page.ORDER_SUCCESS_MESSAGE))

        with allure.step("Проверяем переход по ЛОГО самоката"):
            main_page.click_scooter_logo()
            main_page.wait.until(lambda driver: driver.current_url == main_page.BASE_URL)
            actual_url = main_page.driver.current_url
            assert actual_url == main_page.BASE_URL, (f"Мы не на главной странице")

        with allure.step("Проверяем переход по лого яндекса"):
            yandex_url = main_page.click_yandex_logo()
            assert "ya.ru" in yandex_url.lower()