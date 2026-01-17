import requests
from bs4 import BeautifulSoup

url= "https://www.cnbc.com/world/?region=world"

headers = {
	"User-Agent": (
		"Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
		"AppleWebKit/537.36 (KHTML, like Gecko) "
		"Chrome/119.0.0.0 Safari/537.36"
	),
	"Accept-Language": "en-US,en;q=0.9",
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
	raw_file = "../data/raw_data/web_data.html"
	with open(raw_file, "w", encoding="utf-8") as p:
		p.write(response.text)
	print("Web data saved here", raw_file)
else:
	print("Failed to get page, status:", response.status_code)

soup= BeautifulSoup(response.text, "html.parser")

print("Page snippet:", response.text[:500])  # Print the first 500 characters
