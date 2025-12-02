import requests
from bs4 import BeautifulSoup
import pandas as pd

books = []
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

for page in range(1 , 6):
    url = base_url.format(page)
    response = requests.get(url)
    #Send get request to the url#
    #Get a html page from the url#
    soup = BeautifulSoup(response.text , "html.parser")
    product_cards = soup.select("article.product_pod")


    for card in product_cards:
        title = card.h3.a["title"]
        price = card.select_one(".price_color").text.replace("£", "")
        availability = card.select_one(".availability").text.strip()
        rating = card.p["class"][1]
        link = "https://books.toscrape.com/catalogue/" + card.h3.a["href"]
        books.append([title, price, availability, rating, link])
   
df = pd.DataFrame(books, columns=["Title", "Price (£)", "Availability", "Rating", "Product Link"])
#df.to_csv("books.csv", index=False)

writePath = r'Web_Scraping\data.txt'

with open(writePath, 'w', encoding='utf-8') as f:
    for row in df.itertuples(index=False):
        f.write(" | ".join(map(str, row)) + "\n")
