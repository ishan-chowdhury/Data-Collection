
import requests
from bs4 import BeautifulSoup
import json
import time
from kafka import KafkaProducer

# Kafka Producer
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

base_url = "http://books.toscrape.com/"

for page in range(1, 3):  # stream first 2 pages live
    print(f"Streaming page {page}...")
    url = f"{base_url}catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.select("article.product_pod")

    for product in products:
        title = product.h3.a["title"]
        price = product.select_one(".price_color").text.replace("£", "")
        rating = product.p["class"][1]
        link = base_url + "catalogue/" + product.h3.a["href"]

        book = {
            "title": title,
            "price": float(price),
            "rating": rating,
            "link": link
        }

        producer.send("books", book)
        print("Sent:", book)

        time.sleep(1)  # simulate streaming delay

producer.flush()
print("\n✔ Streaming Finished!")
