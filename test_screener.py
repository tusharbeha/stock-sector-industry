import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

session = requests.Session()
session.headers.update(HEADERS)

def fetch_screener(symbol):
    try:
        url = f"https://www.screener.in/company/{symbol}/"
        response = session.get(url, timeout=10)
        
        if response.status_code != 200:
            return None, None
        
        soup = BeautifulSoup(response.text, "lxml")
        
        # Find the p.sub tag containing sector/industry info (should be 2nd one)
        p_subs = soup.find_all("p", class_="sub")
        
        if len(p_subs) < 2:
            return None, None
        
        # Look for links with title attributes
        sector = None
        industry = None
        
        for link in p_subs[1].find_all("a"):
            title = link.get("title", "")
            text = link.text.strip()
            
            if title == "Sector":
                sector = text
            elif title == "Industry":
                industry = text
        
        return sector, industry
    
    except Exception as e:
        print(f"Exception for {symbol}: {e}")
        return None, None

# Test with multiple symbols
test_symbols = ["BEML", "ASTRAMICRO", "MIDHANI"]

for symbol in test_symbols:
    sector, industry = fetch_screener(symbol)
    print(f"{symbol} - Sector: {sector}, Industry: {industry}")
    time.sleep(0.8)
