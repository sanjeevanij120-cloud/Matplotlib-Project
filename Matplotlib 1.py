# ============================================
# Stock Market Data Analysis using Pandas & Matplotlib
# ============================================

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("stock_market_data.csv")

# -----------------------------
# Basic Information
# -----------------------------
print("="*50)
print("FIRST 5 RECORDS")
print(df.head())

print("="*50)
print("DATASET INFORMATION")
print(df.info())

print("="*50)
print("STATISTICAL SUMMARY")
print(df.describe())

# -----------------------------
# Highest and Lowest Closing Price
# -----------------------------
print("="*50)
print("Highest Closing Price :", df["Close"].max())
print("Lowest Closing Price :", df["Close"].min())

# -----------------------------
# Average Closing Price
# -----------------------------
print("="*50)
print("Average Closing Price :", df["Close"].mean())

# -----------------------------
# Daily Profit/Loss
# -----------------------------
df["Profit/Loss"] = df["Close"] - df["Open"]

print("="*50)
print(df[["Date","Open","Close","Profit/Loss"]])

# -----------------------------
# Graph 1 - Closing Price Trend
# -----------------------------
plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Close"], marker="o")
plt.title("Stock Closing Price")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# Graph 2 - Volume Traded
# -----------------------------
plt.figure(figsize=(10,5))
plt.bar(df["Date"], df["Volume"])
plt.title("Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# Graph 3 - Open vs Close
# -----------------------------
plt.figure(figsize=(10,5))
plt.plot(df["Date"], df["Open"], marker="o", label="Open")
plt.plot(df["Date"], df["Close"], marker="s", label="Close")
plt.title("Open Price vs Close Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# Top 5 Highest Closing Prices
# -----------------------------
top5 = df.nlargest(5, "Close")

print("="*50)
print("TOP 5 HIGHEST CLOSING PRICES")
print(top5[["Date","Close"]])

# -----------------------------
# Lowest 5 Closing Prices
# -----------------------------
low5 = df.nsmallest(5, "Close")

print("="*50)
print("LOWEST 5 CLOSING PRICES")
print(low5[["Date","Close"]])

print("="*50)
print("PROJECT COMPLETED SUCCESSFULLY")
