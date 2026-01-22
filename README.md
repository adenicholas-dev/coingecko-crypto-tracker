# CoinGecko Cryptocurrency Tracker & Comparison Tool

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![CoinGecko API](https://img.shields.io/badge/CoinGecko_API-8DC647?style=flat-square&logo=bitcoin&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)

## 📋 Overview

A Python tool that fetches real-time cryptocurrency data from the CoinGecko API, allowing users to compare multiple cryptocurrencies and analyze market metrics. Track top 50 cryptocurrencies by market cap, compare prices, monitor 24-hour changes, and export data to CSV for further analysis.

Perfect for crypto investors, traders, and enthusiasts who need quick price comparisons and market insights.

## ✨ Features

- 💰 **Real-Time Crypto Data**
  - Fetches top 50 cryptocurrencies by market cap
  - Current prices in USD
  - 24-hour price changes
  - All-time high (ATH) values and dates
  - Market capitalization data

- 🔍 **Flexible Coin Search**
  - Search by coin name (e.g., "Bitcoin")
  - Search by symbol (e.g., "BTC")
  - Search by CoinGecko ID (e.g., "bitcoin")
  - Case-insensitive matching

- 📊 **Multi-Coin Comparison** (2-3 coins)
  - Side-by-side price comparison
  - Highest and lowest price identification
  - Market cap comparison
  - 24-hour change percentage analysis
  - Automatic ranking and insights

- 💾 **CSV Export**
  - Complete dataset export
  - Formatted prices and percentages
  - Ready for Excel/Google Sheets
  - Historical data preservation

- 🎯 **Smart Analysis**
  - Automatically identifies best/worst performers
  - Market cap leaders and followers
  - Price change winners and losers
  - Clear, formatted output

## 🛠️ Technologies Used

- **Python 3.8+** - Core programming language
- **CoinGecko API** - Free cryptocurrency data API
- **Requests** - HTTP library for API calls
- **Pandas** - Data manipulation and CSV export
- **python-dotenv** - Environment variable management

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- CoinGecko API key (optional - free tier available)

### Setup

1. **Clone this repository:**
```bash
   git clone https://github.com/adenicholas-dev/coingecko-crypto-tracker.git
```

2. **Navigate to project directory:**
```bash
   cd coingecko-crypto-tracker
```

3. **Install required packages:**
```bash
   pip install -r requirements.txt
```

4. **Configure API Key (Optional):**
   - Create a `.env` file in the project directory
   - Add your CoinGecko API key (or leave empty for free tier):
```
     API_KEY=your_coingecko_api_key_here
```
   - Get a free API key at [CoinGecko API](https://www.coingecko.com/en/api)

## 🚀 Usage

### Running the Tracker
```bash
python main.py
```

### Example Session
```
What coin do you want to compare? Enter any coin name, symbol or ID (maximum of 3, separated by comma): bitcoin, ethereum, bnb

Comparison Results:
Bitcoin (BTC): $43,256.78
Ethereum (ETH): $2,289.45
Binance Coin (BNB): $312.89

Highest Price: Bitcoin (BTC) - $43,256.78
Lowest Price: Binance Coin (BNB) - $312.89

Highest Market Cap: Bitcoin (BTC) - $846,234,567,890
Lowest Market Cap: Binance Coin (BNB) - $48,123,456,789

Highest 24h Change: Ethereum (ETH) - 5.67%
Lowest 24h Change: Bitcoin (BTC) - 2.34%
```

### Supported Input Formats

**By Name:**
```
bitcoin, ethereum, cardano
```

**By Symbol:**
```
BTC, ETH, ADA
```

**By CoinGecko ID:**
```
bitcoin, ethereum, cardano
```

**Mixed Formats:**
```
BTC, ethereum, cardano
```

### Sample CSV Output

**crypto_list.csv:**
```csv
symbol,id,name,price,market_cap,24h Change (%),ATH (USD),ATH Date
BTC,bitcoin,Bitcoin,"$43,256.78",846234567890,2.34%,"$69,045.00",2021-11-10
ETH,ethereum,Ethereum,"$2,289.45",275123456789,5.67%,"$4,878.26",2021-11-10
BNB,binancecoin,Binance Coin,"$312.89",48123456789,-1.23%,"$686.31",2021-05-10
```

## 📊 Data Points Collected

For each cryptocurrency:
- **Symbol** - Trading ticker (BTC, ETH, etc.)
- **ID** - CoinGecko identifier
- **Name** - Full cryptocurrency name
- **Current Price** - Real-time USD price
- **Market Cap** - Total market capitalization
- **24h Change (%)** - Price change in last 24 hours
- **ATH (USD)** - All-time high price
- **ATH Date** - Date of all-time high

## 📁 Project Structure
```
coingecko-crypto-tracker/
│
├── main.py                    # Main script (your code)
├── .env                       # API key (optional - YOU create)
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── .gitignore                 # Git ignore rules
│
└── Output files (auto-generated):
    └── crypto_list.csv        # Exported cryptocurrency data
```

## 🔧 Dependencies

**requirements.txt:**
```
requests==2.31.0
pandas==2.1.3
python-dotenv==1.0.0
```

Install all with:
```bash
pip install -r requirements.txt
```

## 📝 How It Works

1. **API Request**: Fetches top 50 cryptocurrencies from CoinGecko API
2. **Data Processing**: Extracts and formats relevant metrics
3. **User Input**: Accepts 2-3 coin names/symbols/IDs (comma-separated)
4. **Coin Matching**: Searches for coins using flexible matching
5. **Comparison**: Analyzes prices, market caps, and 24h changes
6. **Results Display**: Shows comparison with highest/lowest values
7. **CSV Export**: Saves complete dataset to `crypto_list.csv`

## ⚙️ Configuration

### Adjust Number of Coins Fetched

Edit `main.py` line 10:
```python
params = {
    "per_page": 50,  # Change to 100, 200, etc.
    # ...
}
```

### Change Currency

Edit `main.py` line 9:
```python
params = {
    "vs_currency": "usd",  # Change to "eur", "gbp", "jpy", etc.
    # ...
}
```

### Add More Price Change Periods

Edit `main.py` line 14:
```python
params = {
    "price_change_percentage": "24h,7d,30d",  # Add more periods
    # ...
}
```

## 🎯 Use Cases

- **Quick Price Checks**: Compare popular cryptocurrencies instantly
- **Investment Research**: Analyze market cap and price trends
- **Portfolio Tracking**: Monitor your crypto holdings
- **Market Analysis**: Track 24-hour changes across multiple coins
- **Data Export**: Export data for spreadsheet analysis
- **Educational**: Learn about cryptocurrency markets

## 🚨 Important Notes

### API Rate Limits
- **Free tier**: 10-50 calls/minute (sufficient for this tool)
- **With API key**: Higher rate limits available
- Tool makes 1 API call per run (very light usage)

### Data Accuracy
- Prices update in real-time from CoinGecko
- Market data sourced from multiple exchanges
- 24h changes calculated automatically
- ATH data tracked historically

### Input Validation
- Must enter 2-3 coins (enforced by the script)
- Handles invalid coin names gracefully
- Case-insensitive search
- Supports multiple input formats

## 🐛 Troubleshooting

### "API key not found" Warning
```bash
# API key is optional - tool works without it on free tier
# To add API key, create .env file with:
API_KEY=your_key_here
```

### "Coin not found" Error
- Check spelling of coin name
- Try using symbol instead (BTC, ETH)
- Verify coin is in top 50 by market cap
- Try CoinGecko ID from their website

### "Rate limit exceeded"
- Wait a minute and try again
- Add API key to .env file for higher limits
- Don't run script too frequently

### CSV File Not Created
```bash
# Ensure pandas is installed
pip install pandas

# Check write permissions in directory
```

## 🛣️ Roadmap

- [ ] Add historical price charts
- [ ] Support for more than 3 coin comparison
- [ ] Portfolio value calculator
- [ ] Price alerts and notifications
- [ ] Technical indicators (RSI, MACD)
- [ ] Sentiment analysis integration
- [ ] Web dashboard with Flask/Django
- [ ] Real-time price updates with WebSockets

## 💡 Advanced Usage

### Batch Comparison Script

Create a file `batch_compare.py`:
```python
from main import crypto_list, find_coin

comparisons = [
    ["bitcoin", "ethereum"],
    ["cardano", "solana"],
    ["polygon", "avalanche"]
]

for coins in comparisons:
    print(f"\n{'='*50}")
    print(f"Comparing: {', '.join(coins)}")
    # Add comparison logic here
```

### Custom Analysis
```python
import pandas as pd

# Load exported data
df = pd.read_csv('crypto_list.csv')

# Find top gainers
top_gainers = df.nlargest(5, '24h Change (%)')
print("Top 5 Gainers:")
print(top_gainers[['name', 'symbol', '24h Change (%)']])
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/PriceAlerts`)
3. Commit your changes (`git commit -m 'Add price alert feature'`)
4. Push to the branch (`git push origin feature/PriceAlerts`)
5. Open a Pull Request

**Ideas for contributions:**
- Add more comparison metrics
- Create visualization charts
- Add historical data tracking
- Build web interface
- Add portfolio management

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is for **informational and educational purposes only**. It is NOT financial advice.

- Cryptocurrency investments are risky
- Do your own research before investing
- Past performance doesn't guarantee future results
- The author is not responsible for financial losses
- Always verify data from multiple sources

## 🙏 Acknowledgments

- Data provided by [CoinGecko API](https://www.coingecko.com/en/api)
- Built with Python and open-source libraries

## 📧 Contact

**Adenikinju Nicholas**

- 📧 Email: your-email@example.com
- 💼 Portfolio: [View My Work](your-canva-portfolio-link)
- 🔗 LinkedIn: [Connect with me](your-linkedin-url)
- 💻 GitHub: [@adenicholas-dev](https://github.com/adenicholas-dev)

---

⭐ **If this tool helps your crypto research, please give it a star!**

*Built with ❤️ by Nicholas | Last Updated: January 2026*