import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
import re

def clean_filename(name):
    return re.sub(r'[\\/*?:"<>|]', "", name)

base_url = "http://books.toscrape.com/"
books = []

if not os.path.exists("book_images"):
    os.makedirs("book_images")

for page in range(1, 6):
    print(f"Scraping page {page}...")
    url = f"{base_url}catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.select("article.product_pod")

    for product in products:
        title = clean_filename(product.h3.a["title"])
        price = product.select_one(".price_color").text.replace("£", "")
        availability = product.select_one(".availability").text.strip()
        rating = product.p["class"][1]
        link = base_url + "catalogue/" + product.h3.a["href"]

        img_src = product.find("img")["src"]
        full_img_url = base_url + img_src.lstrip("../")

        img_path = f"book_images/{title}.jpg"
        img_data = requests.get(full_img_url).content
        with open(img_path, "wb") as f:
            f.write(img_data)

        books.append([title, price, availability, rating, link, full_img_url, img_path])

df = pd.DataFrame(
    books,
    columns=["Title", "Price (£)", "Availability", "Rating", "Product Link", "Image URL", "Image File"]
)

df.to_csv("books_dataset.csv", index=False, encoding="utf-8")

print("\n✔ Done! All pages scraped successfully.")
print("✔ Dataset saved: books_dataset.csv")
print("✔ Images saved in: 'book_images' folder")
