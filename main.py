import os
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#create folders
os.makedirs("plots", exist_ok=True)
os.makedirs("data", exist_ok=True)

#auto companies
indian_auto_companies = {
    "Maruti Suzuki": "MARUTI.NS",
    "Tata Motors": "TATAMOTORS.NS",
    "Mahindra & Mahindra": "M&M.NS",
    "Bajaj Auto": "BAJAJ-AUTO.NS",
    "Hero MotoCorp": "HEROMOTOCO.NS",
    "TVS Motor": "TVSMOTOR.NS",
    "Eicher Motors": "EICHERMOT.NS",
    "Ashok Leyland": "ASHOKLEY.NS",
    "Force Motors": "FORCEMOT.NS",
    "Ola Electric": "OLAELEC.NS"
}

tickers = list(indian_auto_companies.values())


#downloading Data

print("Downloading stock data...")
data = yf.download(tickers, start="2023-01-01")
close_prices = data["Close"]

#rename columns to company names
close_prices.columns = indian_auto_companies.keys()

#basic EDA
print("\nSummary Statistics:")
print(close_prices.describe())
print("\nMissing Values:")
print(close_prices.isna().sum())

#closing price plot
plt.figure(figsize=(14, 7))

for company in close_prices.columns:
    plt.plot(close_prices[company], label=company)

plt.legend()
plt.title("Closing Prices - Indian Automobile Stocks")
plt.xlabel("Date")
plt.ylabel("Price (INR)")
plt.tight_layout()
plt.savefig("plots/closing_prices.png")
plt.close()

print("Saved closing_prices.png")

#correlation heatmap
corr = close_prices.corr()

plt.figure(figsize=(12, 8))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap - Indian Auto Stocks")
plt.tight_layout()
plt.savefig("plots/correlation_heatmap.png")
plt.close()

print("Saved correlation_heatmap.png")

#daily returns
returns = close_prices.pct_change().dropna()
plt.figure(figsize=(12, 6))

for company in returns.columns:
    plt.hist(returns[company], bins=50, alpha=0.4)

plt.title("Returns Distribution - Indian Auto Stocks")
plt.tight_layout()
plt.savefig("plots/returns_distribution.png")
plt.close()

print("Saved returns_distribution.png")

#fetching P/E Ratios

print("\nFetching P/E ratios...")
pe_ratios = {}

for company, ticker in indian_auto_companies.items():
    try:
        info = yf.Ticker(ticker).info
        pe = info.get("trailingPE")
        pe_ratios[company] = pe
    except:
        pe_ratios[company] = None

pe_df = pd.DataFrame.from_dict(pe_ratios, orient="index", columns=["PE_Ratio"])
pe_df.to_csv("data/pe_ratios.csv")

print("\nP/E Ratios:")
print(pe_df)

