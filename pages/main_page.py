from selenium.webdriver.common.by import By
from .base_page import BasePage


class MainPage(BasePage):
    BASE_URL = "https://qa-scooter.education-services.ru/"

    FAQ_ACCORDION = (By.CLASS_NAME, "accordion")
    FAQ_BUTTONS = (By.CLASS_NAME, "accordion__button")  
    FAQ_PANELS = (By.CLASS_NAME, "accordion__panel")  
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    FAQ_HEADER = (By.CLASS_NAME, "Home_FourPart__1uthg")

    ORDER_BUTTONS = {
        "top": (By.CLASS_NAME, "Button_Button__ra12g"),
        "bottom": (By.XPATH,"//button[contains(@class, 'Button_Button__ra12g') and contains(@class, 'Button_Middle__1CSJM')]")
    }


    LOGO_SCOOTER =  (By.CSS_SELECTOR, "a[class*='LogoScooter']")
    LOGO_YANDEX =(By.CSS_SELECTOR, "a[class*='LogoYandex']")

    STATUS_ELEMENT_FOR_SCROLLING = (By.XPATH, "//div[@class='Home_Status__YkfmH' and text()='Курьер забирает самокат']")


    def open(self):
        self.driver.get(self.BASE_URL)
        self._close_cookie_banner()

    def _close_cookie_banner(self):
        if self.is_element_visible(self.COOKIE_BUTTON):
            self.click_element(self.COOKIE_BUTTON)


    def get_faq_items_count(self):
        faq_buttons = self.find_elements(*self.FAQ_BUTTONS)
        return len(faq_buttons)

    def expand_faq_item(self, item_number):

        self.scroll_to_element(self.FAQ_HEADER)
        faq_buttons = self.find_elements(self.FAQ_BUTTONS)
        target_button = faq_buttons[item_number - 1]
        self.wait_for_element_to_be_clickable(target_button)
        target_button.click()
        faq_panels = self.find_elements(self.FAQ_PANELS)
        target_panel = faq_panels[item_number - 1]
        self.wait_for_visibility_of_element(target_panel)


    def get_faq_text(self, item_number):
        index = item_number - 1
        faq_panels = self.find_elements(self.FAQ_PANELS)
        self.wait_for_visibility_of_element(faq_panels[index])
        return faq_panels[index].text


    def click_order_button(self, location):
        button_locator = self.ORDER_BUTTONS[location]

        if location == 'bottom':
            self.scroll_to_element(self.STATUS_ELEMENT_FOR_SCROLLING)

        self.click_element(button_locator)


    
    def click_view_status_button(self):
        self.click_element(self.VIEW_STATUS_BUTTON)
      

    def click_scooter_logo(self):
        self.click_element(self.LOGO_SCOOTER)
        self.wait_for_url_change(expected_url=self.BASE_URL)
        return self.driver.current_url == self.BASE_URL
    
    def is_on_main_page(self):
        return self.driver.current_url == self.BASE_URL


    def click_yandex_logo(self):
        original_window = self.driver.current_window_handle
        self.click_element(self.LOGO_YANDEX)  
        self.wait_for_url_change()
        self.switch_to_new_window(original_window)
        self.wait_for_url_change()
        actual_url = self.get_current_url()
        return actual_url



