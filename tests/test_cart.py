from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def test_add_to_cart():

    driver = get_driver()

    login = LoginPage(driver)
    login.open_site()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    product = ProductPage(driver)
    product.add_product_to_cart()
    product.open_cart()

    assert "cart" in driver.current_url

    driver.quit()