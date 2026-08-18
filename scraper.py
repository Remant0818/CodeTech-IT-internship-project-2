import requests
from bs4 import BeautifulSoup
import csv


URL = "https://quotes.toscrape.com/"


def scrape_quotes():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")

        data = []

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)

            data.append({
                "quote": text,
                "author": author
            })

        return data

    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return []


def save_to_csv(data):
    if not data:
        print("No data to save.")
        return

    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["quote", "author"]
        )

        writer.writeheader()
        writer.writerows(data)

    print("Data saved to quotes.csv")


def main():
    print("=" * 45)
    print("           WEB SCRAPER")
    print("=" * 45)

    data = scrape_quotes()

    print(f"Scraped {len(data)} quotes.")

    for item in data[:5]:
        print(f"\n{item['quote']}")
        print(f"- {item['author']}")

    save_to_csv(data)


if __name__ == "__main__":
    main()