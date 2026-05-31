from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import random

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.BASE_URL = "https://qa-scooter.education-services.ru/"

    FAQ_ACCORDION = (By.CLASS_NAME, "accordion")
    FAQ_BUTTONS = (By.CLASS_NAME, "accordion__button")  # стрелочки для клика
    FAQ_PANELS = (By.CLASS_NAME, "accordion__panel")  # раскрытые тексты ответов
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    FAQ_HEADER = (By.CLASS_NAME, "Home_FourPart__1uthg")

    ORDER_BUTTONS = {
        "top": (By.CLASS_NAME, "Button_Button__ra12g"),
        "bottom": (By.XPATH,"//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM')]")
    }
    STATUS_ELEMENT_FOR_SCROLLING = (By.XPATH, "//div[@class='Home_Status__YkfmH' and text()='Курьер забирает самокат']")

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
    LOGO_SCOOTER =  (By.CSS_SELECTOR, "a[class*='LogoScooter']")
    LOGO_YANDEX =(By.CSS_SELECTOR, "a[class*='LogoYandex']")
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[contains(text(), 'Посмотреть статус')]")

    def open(self):
        self.driver.get(self.BASE_URL)
        self._close_cookie_banner()

    def _close_cookie_banner(self):

            cookie_button = self.wait.until(EC.element_to_be_clickable(self.COOKIE_BUTTON))
            cookie_button.click()
            self.wait.until(EC.invisibility_of_element_located(self.COOKIE_BUTTON))


    def get_faq_items_count(self):
        return len(self.driver.find_elements(*self.FAQ_BUTTONS))

    def expand_faq_item(self, item_number):
        self.scroll_to_faq_header()
        faq_buttons = self.driver.find_elements(*self.FAQ_BUTTONS)
        self.wait.until(EC.element_to_be_clickable(faq_buttons[item_number - 1])).click()


    def scroll_to_faq_header(self):
        faq_header = self.wait.until(EC.visibility_of_element_located(self.FAQ_HEADER))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", faq_header)

    def scroll_to_button_order(self):
        status_element = self.wait.until(EC.visibility_of_element_located(self.STATUS_ELEMENT_FOR_SCROLLING))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", status_element)

    def get_faq_text(self, item_number):
        faq_panels = self.driver.find_elements(*self.FAQ_PANELS)
        self.wait.until(EC.visibility_of(faq_panels[item_number - 1]))
        return faq_panels[item_number - 1].text


    def click_order_button(self, location):
        button_locator = self.ORDER_BUTTONS[location]

        if location == 'bottom':
            self.scroll_to_button_order()


        button = self.wait.until(EC.element_to_be_clickable(button_locator))
        button.click()


    def fill_order(self, order_data):
        self.wait.until(EC.element_to_be_clickable(self.NAME_FIELD)).send_keys(order_data["name"])
        self.wait.until(EC.element_to_be_clickable(self.SURNAME_FIELD)).send_keys(order_data["surname"])
        self.wait.until(EC.element_to_be_clickable(self.ADDRESS_FIELD)).send_keys(order_data["address"])
        self.wait.until(EC.element_to_be_clickable(self.PHONE_FIELD)).send_keys(order_data["phone"])



        station_input = self.wait.until(EC.element_to_be_clickable(self.STATION_INPUT))
        station_input.send_keys(order_data["station"])
        self.wait.until(EC.visibility_of_element_located(self.STATION_DROPDOWN))
        options = self.driver.find_elements(*self.STATION_OPTION)
        for option in options:
            if order_data["station"] in option.text:
                option.click()
                break


        next_button = self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON))
        next_button.click()


        date_field = self.wait.until(EC.element_to_be_clickable(self.DELIVERY_DATE_FIELD))
        date_field.send_keys(order_data["delivery_date"])
        date_field.send_keys(Keys.ENTER)



        dropdown = self.wait.until(EC.element_to_be_clickable(self.DELIVERY_PERIOD_DROPDOWN))
        dropdown.click()

        menu = self.wait.until(EC.visibility_of_element_located(self.DELIVERY_PERIOD_MENU))
        options = self.wait.until(EC.presence_of_all_elements_located(self.DELIVERY_PERIOD_OPTION))
        available_options = [
            option for option in options  if option.is_displayed() and option.is_enabled()
        ]
        selected_option = random.choice(available_options)
        selected_option.click()



        if order_data["color"] == "black":
            self.wait.until(EC.element_to_be_clickable(self.COLOR_BLACK)).click()
        elif order_data["color"] == "grey":
            self.wait.until(EC.element_to_be_clickable(self.COLOR_GREY)).click()

        comment_field = self.wait.until(EC.element_to_be_clickable(self.COMMENT_FIELD))
        comment_field.send_keys(order_data["comment"])

        final_button = self.wait.until(EC.element_to_be_clickable(self.FINAL_ORDER_BUTTON))
        final_button.click()

        yes_button = self.wait.until(EC.element_to_be_clickable(self.YES_BUTTON))
        yes_button.click()
 

    def is_order_success_message_displayed(self):

        message = self.wait.until(EC.visibility_of_element_located(self.ORDER_SUCCESS_MESSAGE))
        return message.is_displayed()

    
    def click_view_status_button(self):
        button = self.wait.until(EC.element_to_be_clickable(self.VIEW_STATUS_BUTTON))
        button.click()
      

    def click_scooter_logo(self):
        logo = self.wait.until(EC.element_to_be_clickable(self.LOGO_SCOOTER))
        logo.click()
      


    def click_yandex_logo(self):
        original_window = self.driver.current_window_handle
        logo = self.wait.until(EC.element_to_be_clickable(self.LOGO_YANDEX))
        logo.click()    

        self.wait.until(lambda driver: len(driver.window_handles) > 1)
        all_windows = self.driver.window_handles


        new_window = None
        for window in all_windows:
            if window != original_window:
                new_window = window
                break

        self.driver.switch_to.window(new_window)

        self.wait.until(lambda driver: driver.current_url != "about:blank")

        actual_url = self.driver.current_url

        self.driver.close()
        self.driver.switch_to.window(original_window)

        return actual_url



