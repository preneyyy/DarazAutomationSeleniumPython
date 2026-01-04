from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Initialize the Chrome driver
driver = webdriver.Chrome()

# Open daraz website
driver.get("https://www.daraz.com.np/#?")

# Wait a moment for the page to load
time.sleep(2)

# Click on the login link
login_button = driver.find_element(By.XPATH, "//a[normalize-space()='Login']")
login_button.click()

# Wait for the login form to appear
time.sleep(2)

# Enter username
username_field = driver.find_element(By.XPATH, "//input[@placeholder='Please enter your Phone or Email']")
username_field.send_keys("abc.com")

# Enter password
password_field = driver.find_element(By.XPATH, "//input[@placeholder='Please enter your password']")
password_field.send_keys("abcd*88")

# Wait before clicking login
time.sleep(3)

# Click the login button
login_submit = driver.find_element(By.XPATH, "//button[text()='LOGIN']")
login_submit.click()

# Wait to see the result
time.sleep(3)

# Close the browser
driver.quit()

