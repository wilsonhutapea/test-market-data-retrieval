import pandas as pd
import yfinance as yf
import logging
import sys

def fetch_usdidr_rates(start_date: str, end_date: str) -> pd.DataFrame:
    """
    Fetches USD/IDR exchange rates from Yahoo Finance.
    """
    logging.info(f"Fetching USD/IDR rates from {start_date} to {end_date}...")
    try:
        ticker = yf.Ticker("IDR=X")
        start = pd.to_datetime(start_date) - pd.Timedelta(days=10)
        end = pd.to_datetime(end_date) + pd.Timedelta(days=10)
        
        df_rates = ticker.history(start=start.strftime('%Y-%m-%d'), end=end.strftime('%Y-%m-%d'))
        
        if df_rates.empty:
            raise ValueError("No data returned from yfinance for IDR=X")
            
        df_rates = df_rates[['Close']].reset_index()
        df_rates['Date'] = pd.to_datetime(df_rates['Date']).dt.tz_localize(None).dt.date
        df_rates.rename(columns={'Date': 'date', 'Close': 'usdidr'}, inplace=True)
        
        logging.info(f"Successfully fetched {len(df_rates)} exchange rate records.")
        return df_rates
    except Exception as e:
        logging.error(f"Failed to fetch USD/IDR data: {e}")
        sys.exit(1)

def add_usdidr_column(df: pd.DataFrame, df_rates: pd.DataFrame) -> pd.DataFrame:
    """
    Merges the USD/IDR exchange rates with the main dataset.
    """
    logging.info("Merging USD/IDR rates into the main dataset...")
    
    # If usdidr already exists, drop it to avoid _x and _y columns after merge
    if 'usdidr' in df.columns:
        df = df.drop(columns=['usdidr'])
        
    df['merge_date'] = pd.to_datetime(df['date'])
    df_rates['merge_date'] = pd.to_datetime(df_rates['date'])
    
    min_date = df['merge_date'].min()
    max_date = df['merge_date'].max()
    
    full_dates = pd.date_range(start=min_date, end=max_date, freq='D')
    df_full_rates = pd.DataFrame({'merge_date': full_dates})
    
    df_full_rates = pd.merge(df_full_rates, df_rates[['merge_date', 'usdidr']], on='merge_date', how='left')
    df_full_rates['usdidr'] = df_full_rates['usdidr'].ffill().bfill()
    
    df_merged = pd.merge(df, df_full_rates, on='merge_date', how='left')
    df_merged.drop(columns=['merge_date'], inplace=True)
    
    logging.info(f"Merged successfully. 'usdidr' missing values count: {df_merged['usdidr'].isna().sum()}")
    return df_merged
