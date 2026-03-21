import time
from utils.driver_setup import get_driver
from utils.logger import log_result

def test_login():

    start = time.time()
    driver = None

    try:
        driver = get_driver()

        driver.get("https://www.saucedemo.com")

        driver.find_element("id", "user-name").send_keys("standard_user")
        driver.find_element("id", "password").send_keys("secret_sauce")
        driver.find_element("id", "login-button").click()

        assert "inventory" in driver.current_url

        status = "PASS"

    except Exception as e:
        status = "FAIL"
        raise e

    finally:
        duration = time.time() - start
        log_result("test_login", status, duration)

        if driver:
            driver.quit()