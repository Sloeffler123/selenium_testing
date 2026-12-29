from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select


# options = Options()
# options.add_experimental_option("detach", True)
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

    def find_all_elems(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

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
    ADD_CART_BTN_LOCATOR = (By.CLASS_NAME, "btn")
    CART_LOCATOR = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    NUMBER_ITEMS_IN_CART_LOCATOR = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    PRODUCTS_LOCATOR = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    PRODUCT_NAME_LOCATOR = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_DESCRIPTION_LOCATOR = (By.CSS_SELECTOR, "[data-test='inventory-item-desc']")
    PRODUCT_IMAGE_LOCATOR = (By.CSS_SELECTOR, "img.inventory_item_img")
    PRODUCT_PRICE_LOCATOR = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_SORT_CONTAINER = (By.CSS_SELECTOR, "[data-test='product-sort-container']")


    def __init__(self, driver):
        super().__init__(driver)

    def url_text(self):
        try:
            return self.wait.until(EC.url_contains(self.URL))
        except TimeoutException:
            return False

    def get_items_add_cart_btn(self):
        try:
            return self.find_all_elems(self.ADD_CART_BTN_LOCATOR)
        except TimeoutException:
            print("elements not found")

    def traverse_carts(self):
        elems = self.get_items_add_cart_btn()
        for index, element in enumerate(elems):
            try:
                self.click(element)
                if index+1 == int(self.find(self.NUMBER_ITEMS_IN_CART_LOCATOR).text):
                    continue
                else:
                    return False
            except Exception as e:
                print(f"Error has occured - {e}")
        return True

    def get_products(self):
        return self.find_all_elems(self.PRODUCTS_LOCATOR)

    def check_text_in_products(self):
        elems = self.get_products()
        result = []
        for elem in elems:
            img = elem.find_element(*self.PRODUCT_IMAGE_LOCATOR)
            result.append(
                {
                    "product_name": elem.find_element(*self.PRODUCT_NAME_LOCATOR).text,
                    "product_descr": elem.find_element(*self.PRODUCT_DESCRIPTION_LOCATOR).text,
                    "product_img": self.driver.execute_script("return arguments[0].complete && arguments[0].naturalWidth > 0;", img),
                    "product_price": elem.find_element(*self.PRODUCT_PRICE_LOCATOR).text
                 }
            )
        return result

    def loop_through_products(self, elems, locator):
        result = []
        for elem in elems:
            result.append(elem.find_element(*locator).text)
        return result
        
    def change_dropdown(self, dropdown_value):
        self.get_dropdown(dropdown_value)

    def get_dropdown(self, dropdown_value):
        try:
            drop_down_elems = self.find(self.PRODUCT_SORT_CONTAINER)
            dropdown = Select(drop_down_elems)
            dropdown.select_by_value(dropdown_value)
        except Exception as e:
            print(f"Error - {e}")

    def convert_price_to_int(self, prices):
        lst = [float(price.replace("$", "")) for price in prices]
        return lst

    def traverse_products(self, dropdown_value):
        elements = self.get_products()
        match dropdown_value:
            case "az" | "za":
                return self.loop_through_products(elements, self.PRODUCT_NAME_LOCATOR)
            case "lohi" | "hilo":
                return self.convert_price_to_int(self.loop_through_products(elements, self.PRODUCT_PRICE_LOCATOR))
            case _:
                raise Exception("No product match")
