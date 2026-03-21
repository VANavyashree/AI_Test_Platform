from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_product_to_cart(self):
        # Wait for inventory page to load
        self.wait.until(EC.url_contains("inventory"))

        # Click add to cart button
        add_btn = self.wait.until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
        )
        add_btn.click()

    def open_cart(self):
        cart = self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_link"))
        )

        # Scroll to element (important for CI/headless)
        self.driver.execute_script("arguments[0].scrollIntoView();", cart)

        # Use JavaScript click (stronger than normal click)
        self.driver.execute_script("arguments[0].click();", cart)