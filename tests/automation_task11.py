"""
automation_task11.py
---------------------
This script:
1. Launches https://www.saucedemo.com/
2. Logs in using valid credentials
3. Fetches:
   - Page title
   - Current URL
   - Entire webpage content
4. Saves webpage content into Webpage_task11_.txt
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def fetch_webpage_details():
    """Launch browser, login, and fetch webpage details"""

    # Setup Chrome WebDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        # Open SauceDemo website
        driver.get("https://www.saucedemo.com/")

        # Login credentials
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        time.sleep(2)  # Wait for dashboard to load

        # Fetch title and URL
        title = driver.title
        current_url = driver.current_url

        print("Page Title:", title)
        print("Current URL:", current_url)

        # Extract entire webpage content
        page_source = driver.page_source

        # Save webpage content to text file
        with open("Webpage_task11_.txt", "w", encoding="utf-8") as file:
            file.write(page_source)

        print("Webpage content saved successfully.")

    finally:
        driver.quit()


if __name__ == "__main__":
    fetch_webpage_details()
