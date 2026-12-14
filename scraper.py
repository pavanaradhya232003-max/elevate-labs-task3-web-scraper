from bs4 import BeautifulSoup
import requests

url = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

try:
  response = requests.get(url, headers=headers, timeout=10)
  response.raise_for_status()

  soup = BeautifulSoup(response.text, "html.parser")
  headlines = soup.find_all(["h2", "h3"])

  with open("headlines.txt", "w", encoding="utf-8") as file:
    count = 0
    for tag in headlines:
      text = tag.get_text(strip=True)
      if len(text) > 15:
        count += 1
        file.write(f"{count}. {text}\n")

  print(f"Saved {count} headlines to headlines.txt")

except requests.RequestException as e:
  print("Failed to fetch page:", e)