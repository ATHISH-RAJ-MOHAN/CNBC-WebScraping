import csv
from bs4 import BeautifulSoup

raw_file = "../data/raw_data/web_data.html"
with open(raw_file, "r", encoding="utf-8") as f:
	html = f.read()
soup=BeautifulSoup(html, "html.parser")

market_data = []
market_cards = soup.find_all("div", class_="MarketCard-container")

for card in market_cards:
	symbol = card.find("span", class_="MarketCard-symbol")
	position = card.find("span", class_="MarketCard-stockPosition")
	change =  card.find("span", class_="MarketCard-changesPct")

	market_data.append([
		symbol.get_text(strip=True),
		position.get_text(strip=True),
		change.get_text(strip=True)
	])
print(f"Length of Market Entries = {len(market_data)}.")


with open("../data/processed_data/market_data.csv", "w", newline="", encoding="utf-8") as f:
	writer= csv.writer(f)
	writer.writerow(["Symbol", "Stock Position", "Change %"])
	writer.writerows(market_data)
print("Market data is successfully saved!")

news_data = []
news_items = soup.find_all("div", class_="LatestNews-container")
for news in news_items:
	timestamp = news.find("time", class_="LatestNews-timestamp")
	headline = news.find("a", class_="LatestNews-headline")
	if timestamp and headline:
		news_data.append([
			timestamp.get_text(strip=True),
			headline.get_text(strip=True),
			headline["href"]
		])
print(f"Length of News Entries = {len(news_data)}.")

with open("../data/processed_data/news_data.csv", "w", newline="", encoding="utf-8") as f:
	writer= csv.writer(f)
	writer.writerow(["Timestamp", "Title", "Link"])
	writer.writerows(news_data)
print("News data is successfully saved!")
