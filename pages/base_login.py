from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

class BasePage:
    
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def go_to_url(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()

    def type_text(self, locator, text):
        elem = self.find(locator)
        elem.send_keys(text)


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USERNAME_LOCATOR = (By.CSS_SELECTOR, "[data-test='username']")
    PASSWORD_LOCATOR = (By.CSS_SELECTOR, "[data-test='password']")
    LOGIN_BUTTON_LOCATOR = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test='error']")

    
    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        self.go_to_url(self.URL)
        self.type_text(self.USERNAME_LOCATOR, username)
        self.type_text(self.PASSWORD_LOCATOR, password)
        self.click(self.LOGIN_BUTTON_LOCATOR)
        
    def error_text(self):
        try:
             return self.find(self.ERROR_LOCATOR).is_displayed()
        except TimeoutException:
            return False

class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"
    CART_BTN_LOCATOR = (By.CLASS_NAME, "btn")

    def __init__(self, driver):
        super().__init__(driver)

    def url_text(self):
        try:
            return self.wait.until(EC.url_contains(self.URL))
        except TimeoutException:
            return False

    def get_items_add_cart_btn(self):
        try:
            elems = self.wait.until(EC.visibility_of_all_elements_located(self.CART_BTN_LOCATOR))
            print(len(elems))
            
        except TimeoutException:
            print("element not found")
    
    
login = LoginPage(driver)
login.login("standard_user", "secret_sauce")
inventory = InventoryPage(driver)
inventory.get_items_add_cart_btn()