import yfinance as yf
import pandas as pd
import os
import sys

# Add project root to path so we can import from modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.dataset import save_dataset
from modules.preview import print_dataset_preview

# 1. Define ticker for JKSE (Jakarta Composite Index)
JKSE_TICKER = "^JKSE"

# 2. Hardcode the IDX80 stocks
IDX80_STOCKS = [
    "AADI", "ACES", "ADMR", "ADRO", "AKRA", "AMMN", "AMRT", "ANTM", "ARTO", "ASII",
    "BBCA", "BBNI", "BBRI", "BBTN", "BMRI", "BREN", "BRMS", "BRPT", "BSDE", "BTPS",
    "BUKA", "BUMI", "CMRY", "CPIN", "CTRA", "CUAN", "DSNG", "DSSA", "ELSA", "EMTK",
    "ENRG", "ERAA", "ESSA", "EXCL", "GOTO", "HEAL", "HRTA", "HRUM", "ICBP", "INCO",
    "INDF", "INDY", "INKP", "INTP", "ISAT", "ITMG", "JPFA", "JSMR", "KIJA", "KLBF",
    "KPIG", "MAPA", "MAPI", "MBMA", "MDKA", "MEDC", "MIKA", "MTEL", "MYOR", "NCKL",
    "PANI", "PGAS", "PGEO", "PNLF", "PTBA", "PTRO", "PWON", "RAJA", "RATU", "SCMA",
    "SIDO", "SMGR", "SMRA", "SSIA", "TAPG", "TLKM", "TOWR", "UNTR", "UNVR", "WIFI"
]

def format_ticker(ticker):
    """3. Convert IDX tickers to Yahoo Finance format (e.g. .JK suffix)."""
    if ticker == JKSE_TICKER:
        return ticker
    return f"{ticker}.JK"

def main():
    # Convert all tickers to Yahoo Finance format
    yf_tickers = [format_ticker(t) for t in [JKSE_TICKER] + IDX80_STOCKS]
    print("yf_tickers:", yf_tickers)
    
    all_data = []
    successful_tickers = 0
    
    print(f"Starting download for {len(yf_tickers)} tickers...")
    
    # 4. Download data using yfinance
    # Use auto_adjust=True to handle dividends and stock splits.
    # Yahoo Finance adjust historical prices (Open, High, Low, Close) based on splits
    # and dividend payouts to reflect the true economic return when auto_adjust=True.
    for ticker in yf_tickers:
        print(f"Downloading {ticker}...")
        try:
            # Ticker object
            t = yf.Ticker(ticker)
            
            # Fetch historical data with auto_adjust=True
            df = t.history(period="max", auto_adjust=True)
            
            if df is None or df.empty:
                print(f"  Warning: No data found for {ticker}. Skipping.")
                continue
                
            # 5. Reset index so the Date becomes a column
            df = df.reset_index()
            
            # Ensure column names are lowercase (date, open, high, low, close, volume)
            df.columns = [str(col).lower() for col in df.columns]
            
            # Ensure proper date formatting (YYYY-MM-DD)
            if 'date' in df.columns:
                # Extract the date part directly without converting to UTC.
                # Converting to UTC can shift midnight in Asian markets back to the previous day.
                df['date'] = pd.to_datetime(df['date']).dt.date
            else:
                print(f"  Warning: No date column found for {ticker}")
                continue
            
            # 6. Add a ticker column
            df['ticker'] = ticker
            
            # 7. Keep only these required columns
            required_cols = ['date', 'ticker', 'open', 'high', 'low', 'close', 'volume']
            
            # Verify and retain only the necessary columns
            available_cols = [c for c in required_cols if c in df.columns]
            df = df[available_cols]
            
            # Gracefully fill missing expected columns with NA
            for col in required_cols:
                if col not in df.columns:
                    df[col] = pd.NA
                    
            # Reorder strictly to match required layout
            df = df[required_cols]
            
            # Handle missing data gracefully: drop rows where core price features are all NaN
            df = df.dropna(subset=['open', 'high', 'low', 'close'], how='all')
            
            all_data.append(df)
            successful_tickers += 1
            
        except Exception as e:
            print(f"  Failed to download data for {ticker}: {e}")

    if not all_data:
        print("No data was successfully downloaded. Exiting.")
        return

    # 8. Concatenate all tickers into a single dataframe
    print("Concatenating data...")
    final_df = pd.concat(all_data, ignore_index=True)
    
    # Sort by date and ticker for a clean dataset output
    final_df = final_df.sort_values(by=['date', 'ticker']).reset_index(drop=True)
    
    # Output: Export the dataset
    output_filename = os.path.join("data", "processed", "idx80_OHLCV_quant_dataset_v2.csv")
    save_dataset(final_df, output_filename)
    
    # Calculate required summary metrics
    num_rows = len(final_df)
    min_date = final_df['date'].min()
    max_date = final_df['date'].max()
    
    # Final step: Print statistics
    print("\n--- Summary ---")
    print(f"Number of tickers downloaded: {successful_tickers}")
    print(f"Number of rows in the final dataset: {num_rows}")
    print(f"Date range of the dataset: {min_date} to {max_date}")
    print(f"Data exported to: {output_filename}")
    
    # Print dataset preview for AI agents
    print_dataset_preview(final_df)

if __name__ == "__main__":
    main()
