from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:

    CART_LINK = (By.CSS_SELECTOR, "#cart")
    CART_ITEM_NAME = (By.CSS_SELECTOR, ".cart-item-title")
    CART_ITEM_PRICE = (By.CSS_SELECTOR, ".cart-item-price")
    CART_TOTAL = (By.CSS_SELECTOR, "#cart-total")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        ).click()

    def get_cart_item_name(self):
        return self.wait.until(
            EC.presence_of_element_located(self.CART_ITEM_NAME)
        ).text

    def get_cart_item_price(self):
        return self.wait.until(
            EC.presence_of_element_located(self.CART_ITEM_PRICE)
        ).text

    def get_cart_total(self):
        return self.wait.until(
            EC.presence_of_element_located(self.CART_TOTAL)
        ).text