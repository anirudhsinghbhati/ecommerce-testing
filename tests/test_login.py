from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login():

    driver = webdriver.Chrome()

    driver.maximize_window()

    driver.get("https://www.saucedemo.com/")

    # Enter username
    driver.find_element(By.ID, "user-name").send_keys("standard_user")

    # Enter password
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    # Click login
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    # Assertion
    assert "inventory" in driver.current_url
    driver.save_screenshot("screenshots/error.png")
    print("LOGIN TEST PASSED")

    driver.quit()