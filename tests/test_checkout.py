from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_checkout():

    driver = webdriver.Chrome()

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Add product
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Open cart
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Checkout
    driver.find_element(By.ID, "checkout").click()

    # User details
    driver.find_element(By.ID, "first-name").send_keys("Anirudh")
    driver.find_element(By.ID, "last-name").send_keys("Singh")
    driver.find_element(By.ID, "postal-code").send_keys("302022")

    driver.find_element(By.ID, "continue").click()

    driver.find_element(By.ID, "finish").click()

    time.sleep(2)

    success = driver.find_element(By.CLASS_NAME, "complete-header").text

    assert "Thank you" in success

    print("CHECKOUT TEST PASSED")

    driver.quit()