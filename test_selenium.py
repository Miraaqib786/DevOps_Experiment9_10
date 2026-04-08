# selenium_wikipedia_experiment.py

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

# -------------------------------
# Step 1: Setup ChromeDriver
# -------------------------------
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# -------------------------------
# Step 2: Open Wikipedia
# -------------------------------
driver.get("https://www.wikipedia.org")
print("Opened Wikipedia")

time.sleep(2)

# -------------------------------
# Step 3: Locate search box
# -------------------------------
search_box = driver.find_element(By.ID, "searchInput")

# -------------------------------
# Step 4: Perform search
# -------------------------------
search_query = "Selenium (software)"
search_box.send_keys(search_query)
search_box.send_keys(Keys.RETURN)

time.sleep(7)

# -------------------------------
# Step 5: Fetch and print page title
# -------------------------------
print("Page Title:", driver.title)

# -------------------------------
# Step 6: Validate search results
# -------------------------------
if "Selenium" in driver.title:
    print("Test Passed ✅ Search results page loaded correctly")
else:
    print("Test Failed ❌ Search results page not loaded correctly")

# -------------------------------
# Step 7: Close browser
# -------------------------------
driver.quit()
print("Browser closed")