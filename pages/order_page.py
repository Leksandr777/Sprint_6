from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage
import random

class OrderPage(BasePage):

    NEXT_BUTTON = (By.XPATH, '//button[contains(text(), "Далее")]')
    NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    STATION_DROPDOWN = (By.CLASS_NAME, "select-search__options")
    STATION_OPTION = (By.CLASS_NAME, "select-search__option")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")

    DELIVERY_DATE_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DELIVERY_PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")
    DELIVERY_PERIOD_MENU = (By.CLASS_NAME, "Dropdown-menu")
    DELIVERY_PERIOD_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and @role='option']")

    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")

    FINAL_ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")
 
    ORDER_SUCCESS_MESSAGE = (By.XPATH, "//div[@class='Order_ModalHeader__3FDaJ' and contains(text(), 'Заказ оформлен')]")
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[contains(text(), 'Посмотреть статус')]")

    def scroll_to_button_order(self):
        self.scroll_to_element(self.STATUS_ELEMENT_FOR_SCROLLING)

    def fill_order(self, order_data):
        self.send_keys_to_element(self.NAME_FIELD, order_data["name"])
        self.send_keys_to_element(self.SURNAME_FIELD, order_data["surname"])
        self.send_keys_to_element(self.ADDRESS_FIELD, order_data["address"])
        self.send_keys_to_element(self.PHONE_FIELD, order_data["phone"])

        station_input = self.find_element(self.STATION_INPUT)
        station_input.send_keys(order_data["station"])
        self.wait_for_visibility(self.STATION_DROPDOWN)
        options = self.find_elements(self.STATION_OPTION)
        for option in options:
            if order_data["station"] in option.text:
                option.click()
                break

        self.click_element(self.NEXT_BUTTON)


        self.send_keys_to_element(self.DELIVERY_DATE_FIELD, order_data["delivery_date"])
        date_field = self.find_element(self.DELIVERY_DATE_FIELD)  
        date_field.send_keys(Keys.ENTER)

        self.click_element(self.DELIVERY_PERIOD_DROPDOWN)
        self.wait_for_visibility(self.DELIVERY_PERIOD_MENU)

        options = self.find_elements(self.DELIVERY_PERIOD_OPTION)
        available_options = [
            option for option in options  if option.is_displayed() and option.is_enabled()
        ]
        selected_option = random.choice(available_options)
        selected_option.click()



        if order_data["color"] == "black":
            self.click_element(self.COLOR_BLACK)
        elif order_data["color"] == "grey":
            self.click_element(self.COLOR_GREY)

        self.send_keys_to_element(self.COMMENT_FIELD, order_data["comment"])
        self.click_element(self.FINAL_ORDER_BUTTON)
        self.click_element(self.YES_BUTTON)

    def is_order_success_message_displayed(self):

        return self.is_element_visible(self.ORDER_SUCCESS_MESSAGE)

    def click_view_status_button(self):
        self.click_element(self.VIEW_STATUS_BUTTON)
        self.wait_for_invisibility(self.ORDER_SUCCESS_MESSAGE)
