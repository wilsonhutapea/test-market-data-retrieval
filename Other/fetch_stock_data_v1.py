#!/usr/bin/env python
# -*- coding: UTF-8 -*-
#


"""
... 
"""

# from pandas_datareader import data as pdr
import yfinance as yf

def test_yfinance():
    for symbol in ['BBCA.JK','^JKSE']:
        print(">>", symbol, end=' ... ')
        data = yf.download(symbol, start='2026-03-10')
        # get_data_yahoo(symbol,start='2020-09-25', end='2020-10-02')
        
        if symbol == 'BBCA.JK':
            df = data.copy()
            if hasattr(df.columns, 'levels'):
                # Handle multi-index columns returned by yfinance
                df = df.stack(level=1, future_stack=True) if 'future_stack' in df.stack.__code__.co_varnames else df.stack(level=1)
            
            df = df.reset_index()
            df.columns = [str(c).lower() for c in df.columns]
            
            # Ensure 'ticker' column exists if it wasn't added by stack
            if 'ticker' not in df.columns:
                df['ticker'] = symbol
                
            df = df[['date', 'ticker', 'open', 'high', 'low', 'close', 'volume']]
            df.to_csv('test_BBCA_OHLCV.csv', index=False)
        print(data)

if __name__ == "__main__":
    test_yfinance()
