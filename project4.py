import requests
from bs4 import BeautifulSoup
import json

# Website URL
url = "https://quotes.toscrape.com/"

# Send HTTP Request
response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    data = []

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        tags = [
            tag.text for tag in quote.find_all("a", class_="tag")
        ]

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": tags
        })

    # Save data in JSON file
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    # Save data in Text file
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for item in data:
            file.write(item["Quote"] + "\n")
            file.write("Author: " + item["Author"] + "\n")
            file.write("Tags: " + ", ".join(item["Tags"]) + "\n\n")

    print("Quotes scraped successfully!")
    print("Total Quotes:", len(data))
    print("Data saved in quotes.json and quotes.txt")

else:
    print("Failed to fetch website!")
    print("Status Code:", response.status_code)