from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_add_to_cart():

    driver = webdriver.Chrome()

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    # Add product to cart
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Open cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    time.sleep(2)

    # Verify product exists
    product = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    assert product == "Sauce Labs Backpack"

    print("CART TEST PASSED")

    driver.quit()