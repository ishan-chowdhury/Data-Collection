from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Start Chrome browser
driver = webdriver.Chrome()

# Open website
driver.get("https://books.toscrape.com/")

time.sleep(2)  # Wait for full load

# Collect book titles
books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod h3 a")

for book in books:
    print(book.get_attribute("title"))

driver.quit()
