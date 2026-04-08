# selenium_js_test.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Setup ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# Step 2: Open local HTML page
driver.get(r"file:///C:/Users/Mtechbro-94/Desktop/DevOps10_11/js_test.html")
print("Opened local JS test page")

time.sleep(2)

# Step 3: Locate input fields and button
num1_input = driver.find_element(By.ID, "num1")
num2_input = driver.find_element(By.ID, "num2")
add_button = driver.find_element(By.TAG_NAME, "button")
result_span = driver.find_element(By.ID, "result")

# Step 4: Provide input values
num1_input.send_keys("10")
num2_input.send_keys("25")

# Step 5: Click Add button
add_button.click()

time.sleep(5)  # Wait for JS to calculate

# Step 6: Fetch result
result = result_span.text
print("Result displayed:", result)

# Step 7: Validate result
if result == "35":
    print("Test Passed ✅ JavaScript calculation is correct")
else:
    print("Test Failed ❌")

# Step 8: Close browser
driver.quit()
print("Browser closed")