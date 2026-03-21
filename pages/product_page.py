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
        # Ensure inventory page is loaded
        self.wait.until(EC.url_contains("inventory"))

        # Click cart icon
        cart = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        cart.click()

        # Wait until cart page loads
        self.wait.until(EC.url_contains("cart"))