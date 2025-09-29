import requests
from bs4 import BeautifulSoup
import csv

# URL for OLX search
URL = "https://www.olx.in/items/q-car-cover"

# Headers to mimic a browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

def scrape_olx(url):
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    results = []

    # Each listing is inside an <li> or <div>, structure can vary
    for item in soup.select("li.EIR5N, div._2tW1I"):
        title = item.select_one("._2tW1I")
        price = item.select_one("._89yzn")
        link = item.select_one("a")

        if title and price and link:
            results.append({
                "title": title.get_text(strip=True),
                "price": price.get_text(strip=True),
                "link": "https://www.olx.in" + link["href"]
            })

    return results


def save_to_csv(data, filename="olx_car_cover.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "link"])
        writer.writeheader()
        writer.writerows(data)
    print(f"Saved {len(data)} results to {filename}")


if __name__ == "__main__":
    data = scrape_olx(URL)
    save_to_csv(data)
