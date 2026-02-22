# Stock Sector & Industry Classifier

A Python tool that fetches sector and industry information for Indian stocks from multiple sources (yfinance and screener.in).

## Overview

This project reads a CSV file containing stock symbols and retrieves their sector and industry classifications using two different data sources:
1. **yfinance** - Yahoo Finance API
2. **screener.in** - Indian stock market website scraping

The results are compiled into a single CSV output file with data from both sources for comparison.

## Requirements

- Python 3.10+
- See [requirements.txt](requirements.txt) for dependencies

## Installation

1. Clone or download the project
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate  # On Windows
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Main Script

Run the main scraper:
```bash
python script.py
```

**Input:** `stocks.csv` (should contain a `SYMBOL` column)

**Output:** `stocks_sector_industry_raw.csv` with columns:
- `SYMBOL` - Stock symbol
- `YF_SECTOR` - Sector from yfinance
- `YF_INDUSTRY` - Industry from yfinance
- `SCR_SECTOR` - Sector from screener.in
- `SCR_INDUSTRY` - Industry from screener.in

### Test Script

Test the screener.in function with sample symbols:
```bash
python test_screener.py
```

## Configuration

In `script.py`, you can adjust:
- `INPUT_FILE` - Input CSV file path (default: `stocks.csv`)
- `OUTPUT_FILE` - Output CSV file path (default: `stocks_sector_industry_raw.csv`)
- `REQUEST_DELAY` - Delay between requests in seconds (default: 0.8)

## Notes

- The script uses a request delay to avoid being blocked by screener.in
- Some stocks may not have data available from both sources
- yfinance requires the `.NS` suffix for NSE (National Stock Exchange) symbols

## Dependencies

- **pandas** - Data manipulation
- **yfinance** - Stock data fetching
- **requests** - HTTP requests
- **beautifulsoup4** - Web scraping
- **lxml** - HTML/XML parsing
- **tqdm** - Progress bar display
