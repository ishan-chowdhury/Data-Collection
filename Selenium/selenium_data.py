from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time

options = Options()
options.add_argument("--headless") 

driver = webdriver.Chrome(options=options)

books = []

for page in range(1, 6):
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    driver.get(url)
    time.sleep(2)

    product_cards = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

    for card in product_cards:
        title = card.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = card.find_element(By.CSS_SELECTOR, ".price_color").text.replace("£", "")
        availability = card.find_element(By.CSS_SELECTOR, ".availability").text.strip()
        rating = card.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class").split()[-1]
        link = card.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("href")

        books.append([title, price, availability, rating, link])

driver.quit()

df = pd.DataFrame(books, columns=["Title", "Price (£)", "Availability", "Rating", "Product Link"])
df.to_csv("selenium_books.csv", index=False, encoding="utf-8")

print("Scraping complete! File saved: selenium_books.csv")
