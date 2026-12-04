from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
driver.maximize_window()
time.sleep(2)

# Save a screenshot to a file
driver.save_screenshot("wikipedia_screenshot.png")
print("Screenshot saved.")

# Alternative: receive screenshot data as Base64 text
screenshot_b64 = driver.get_screenshot_as_base64()

# Alternative: receive screenshot data as PNG bytes
screenshot_bytes = driver.get_screenshot_as_png()
