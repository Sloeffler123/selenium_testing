import pytest
from pages.base_login import LoginPage
from pages.base_login import InventoryPage
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def login_standard_user(login_page, inventory_page):
    login_page.login("standard_user", "secret_sauce")
    return inventory_page

@pytest.fixture
def inventory_page(driver):
    return InventoryPage(driver)
