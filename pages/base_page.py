from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def scroll_to_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
        
    def wait_for_url_change(self, expected_url=None):
        if expected_url:
            self.wait.until(lambda driver: driver.current_url == expected_url)
        else:
            self.wait.until(lambda driver: driver.current_url != "about:blank")

    def switch_to_new_window(self, original_window):
        all_windows = self.driver.window_handles
        for window in all_windows:
            if window != original_window:
                self.driver.switch_to.window(window)
                break
        
    def send_keys_to_element(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.send_keys(text)

    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def wait_for_visibility_of_element(self, element):
        return self.wait.until(EC.visibility_of(element))

    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def get_current_url(self):
        return self.driver.current_url