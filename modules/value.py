import pandas as pd
import logging

def compute_value_column(df: pd.DataFrame) -> pd.DataFrame:
    """
    Computes the 'value' column derived from 'volume' and 'close' price.
    """
    logging.info("Computing 'value' column...")
    try:
        df["value"] = df["volume"] * df["close"]
        return df
    except Exception as e:
        logging.error(f"Error computing 'value' column: {e}")
        return df
