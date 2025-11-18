from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SearchResultsPage:

    PRODUCT_RESULTS = (By.CSS_SELECTOR, ".product-item")  # <-- update

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_results(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_RESULTS)
        )

    def open_first_product(self):
        results = self.get_results()
        results[0].click()

