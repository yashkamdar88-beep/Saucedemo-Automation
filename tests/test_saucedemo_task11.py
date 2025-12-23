"""
test_saucedemo_task11.py
-----------------------
Pytest test cases to validate:
1. Title of the web application
2. Homepage URL
3. Dashboard URL after login
Includes both positive and negative scenarios
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


@pytest.fixture
def driver():
    """Setup and teardown WebDriver"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


# -------------------- POSITIVE TEST CASES --------------------

def test_positive_title(driver):
    driver.get("https://www.saucedemo.com/")
    assert driver.title == "Swag Labs"


def test_positive_homepage_url(driver):
    driver.get("https://www.saucedemo.com/")
    assert driver.current_url == "https://www.saucedemo.com/"


def test_positive_dashboard_url(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    assert "inventory.html" in driver.current_url


# -------------------- NEGATIVE TEST CASES --------------------

def test_negative_title(driver):
    driver.get("https://www.saucedemo.com/")
    assert driver.title != "Invalid Title"


def test_negative_homepage_url(driver):
    driver.get("https://www.saucedemo.com/")
    assert driver.current_url != "https://www.invalidurl.com/"


def test_negative_dashboard_url(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)
    assert "inventory.html" not in driver.current_url
