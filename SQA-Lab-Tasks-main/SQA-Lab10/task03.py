from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com")

# Locate the logo element
logo = driver.find_element(By.ID, "hplogo")

# Capture only this element
logo.screenshot("google_logo.png")
print("Element screenshot saved.")

driver.quit()