## DSCI 560 – Lab 1

This repository contains my work for **Lab Assignment 1**.  
All tasks were completed on an Ubuntu VM using a Python virtual environment.

### **Contents**
- `scripts/task_1.py` — simple input + greeting script  
- `scripts/web_scraper.py` — downloads CNBC World page HTML  
- `scripts/data_filter.py` — extracts market + news data into CSVs  
- `data/raw_data/web_data.html` — saved HTML from web scraping  
- `data/processed_data/market_data.csv`  
- `data/processed_data/news_data.csv`

### **How to Run**
```bash
source venv/bin/activate
python3 scripts/task_1.py
python3 scripts/web_scraper.py
python3 scripts/data_filter.py
```

### **Tools Used**
- Ubuntu Linux  
- Python 3  
- pip  
- requests  
- beautifulsoup4  
