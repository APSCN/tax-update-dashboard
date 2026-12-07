import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime

url = "https://www.irs.gov/publications/p15"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

page_title = soup.title.text

with open("data.json", "r") as file:
    data = json.load(file)

data["lastRefresh"] = datetime.now().strftime("%Y-%m-%d %H:%M")

data["sources"][0]["notes"] = page_title

with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

print(page_title)
