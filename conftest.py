import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

