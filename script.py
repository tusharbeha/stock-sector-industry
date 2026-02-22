import pandas as pd
import yfinance as yf
import requests
from bs4 import BeautifulSoup
import time
from tqdm import tqdm

# ==========================
# CONFIG
# ==========================

INPUT_FILE = "stocks.csv"
OUTPUT_FILE = "stocks_sector_industry_raw.csv"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

REQUEST_DELAY = 0.8  # delay to avoid blocking

# ==========================
# READ CSV
# ==========================

df = pd.read_csv(INPUT_FILE)

if "SYMBOL" not in df.columns:
    raise Exception("CSV must contain 'SYMBOL' column")

symbols = df["SYMBOL"].dropna().unique().tolist()

# ==========================
# SESSION FOR SCRAPER
# ==========================

session = requests.Session()
session.headers.update(HEADERS)

# ==========================
# FETCH FROM YFINANCE
# ==========================

def fetch_yfinance(symbol):
    try:
        ticker = yf.Ticker(f"{symbol}.NS")
        info = ticker.info
        
        return (
            info.get("sector"),
            info.get("industry")
        )
    except Exception:
        return None, None

# ==========================
# FETCH FROM SCREENER
# ==========================

def fetch_screener(symbol):
    try:
        url = f"https://www.screener.in/company/{symbol}/"
        response = session.get(url, timeout=10)
        
        if response.status_code != 200:
            return None, None
        
        soup = BeautifulSoup(response.text, "lxml")
        
        # Find the p.sub tag containing sector/industry info (should be the first one with links)
        p_subs = soup.find_all("p", class_="sub")
        
        if len(p_subs) < 2:
            return None, None
        
        # Look for links with title attributes in p_subs[1]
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
        print(f"Error fetching screener for {symbol}: {e}")
        import traceback
        traceback.print_exc()
        return None, None

# ==========================
# MAIN LOOP
# ==========================

results = []

for symbol in tqdm(symbols):
    
    # YFINANCE
    yf_sector, yf_industry = fetch_yfinance(symbol)
    
    # SCREENER
    scr_sector, scr_industry = fetch_screener(symbol)
    
    results.append({
        "SYMBOL": symbol,
        "YF_SECTOR": yf_sector,
        "YF_INDUSTRY": yf_industry,
        "SCR_SECTOR": scr_sector,
        "SCR_INDUSTRY": scr_industry
    })
    
    time.sleep(REQUEST_DELAY)

# ==========================
# EXPORT
# ==========================

output_df = pd.DataFrame(results)
output_df.to_csv(OUTPUT_FILE, index=False)

print(f"\nCompleted. Output saved to {OUTPUT_FILE}")