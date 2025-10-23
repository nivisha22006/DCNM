import pandas as pd
import numpy as np
import re


data = {
    "Name": ["Bitcoin", "Ethereum", "Dogecoin", "Cardano"],
    "Price": ["$27,450.45", "$1,835.50", "$0.067", "$0.254"],
    "% Change 24h": ["+2.45%", "-1.21%", "N/A", "+3.01%"],
    "Market Cap": ["$520B", "$220B", "N/A", "$8.6B"]
}


raw_df = pd.DataFrame(data)


def clean_crypto_data(df):
    cleaned_df = df.copy()


    cleaned_df["Price"] = cleaned_df["Price"].replace('[\$,]', '', regex=True).astype(float)

 
    cleaned_df["% Change 24h"] = cleaned_df["% Change 24h"].replace('[\+,%]', '', regex=True)
    cleaned_df["% Change 24h"] = pd.to_numeric(cleaned_df["% Change 24h"], errors='coerce')


    def convert_market_cap(value):
        if not isinstance(value, str) or value.strip().upper() == "N/A":
            return np.nan
        value = value.replace('$', '').upper()
        if value.endswith('B'):
            return float(value[:-1]) * 1e9
        elif value.endswith('M'):
            return float(value[:-1]) * 1e6
        else:
            return pd.to_numeric(value, errors='coerce')

    cleaned_df["Market Cap"] = cleaned_df["Market Cap"].apply(convert_market_cap)

    return cleaned_df


cleaned_df = clean_crypto_data(raw_df)


print("✅ Cleaned Crypto Data:")
print(cleaned_df)


cleaned_df.to_csv("cleaned_crypto.csv", index=False)
print("\n📁 File saved as cleaned_crypto.csv")
