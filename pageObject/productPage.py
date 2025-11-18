from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:

    PRODUCT_NAME = (By.CSS_SELECTOR, ".product-title")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-price")
    ADD_TO_CART = (By.CSS_SELECTOR, "#add-to-cart")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_product_name(self):
        return self.wait.until(
            EC.presence_of_element_located(self.PRODUCT_NAME)
        ).text

    def get_product_price(self):
        return self.wait.until(
            EC.presence_of_element_located(self.PRODUCT_PRICE)
        ).text

    def add_to_cart(self):
        btn = self.wait.until(
            EC.element_to_be_clickable(self.ADD_TO_CART)
        )
        btn.click()