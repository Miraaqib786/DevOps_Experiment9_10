# selenium_full_test.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

driver.get("file:///C:/Users/Mtechbro-94/Desktop/DevOps10_11/js_test.html")
time.sleep(5)

# Elements
num1 = driver.find_element(By.ID, "num1")
num2 = driver.find_element(By.ID, "num2")

add_btn = driver.find_element(By.ID, "addBtn")
sub_btn = driver.find_element(By.ID, "subBtn")
mul_btn = driver.find_element(By.ID, "mulBtn")
div_btn = driver.find_element(By.ID, "divBtn")
clear_btn = driver.find_element(By.ID, "clearBtn")

result = driver.find_element(By.ID, "result")

# Helper function
def run_test(a, b, button, expected, test_name):
    num1.clear()
    num2.clear()
    
    num1.send_keys(a)
    num2.send_keys(b)
    
    button.click()
    time.sleep(1)
    
    output = result.text.replace("Result:", "").strip()
    
    if output == expected:
        print(f"{test_name} Passed ✅")
    else:
        print(f"{test_name} Failed ❌ (Got: {output})")

    clear_btn.click()
    time.sleep(1)

# -------------------------------
# Run All Test Cases
# -------------------------------

run_test("10", "5", add_btn, "15", "Addition Test")
run_test("10", "5", sub_btn, "5", "Subtraction Test")
run_test("10", "5", mul_btn, "50", "Multiplication Test")
run_test("10", "5", div_btn, "2", "Division Test")

# Edge case: divide by zero
num1.send_keys("10")
num2.send_keys("0")
div_btn.click()
time.sleep(1)

error_msg = driver.find_element(By.ID, "message").text

if "Cannot divide by zero" in error_msg:
    print("Divide by Zero Test Passed ✅")
else:
    print("Divide by Zero Test Failed ❌")

driver.quit()