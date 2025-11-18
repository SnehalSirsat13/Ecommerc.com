from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    SEARCH_BAR = (By.CSS_SELECTOR, "#search")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def search_product(self, product_name):
        search_box = self.wait.until(
            EC.presence_of_element_located(self.SEARCH_BAR)
        )
        search_box.clear()
        search_box.send_keys(product_name)
        search_box.send_keys(Keys.ENTER)