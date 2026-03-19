import pandas as pd
import logging
import sys
import os
import glob
import re
from typing import Tuple

def get_latest_dataset_version(directory: str, prefix: str) -> Tuple[str, int]:
    """
    Scans a directory for dataset files matching a prefix and returns 
    the file path and version number of the latest version.
    """
    pattern = os.path.join(directory, f"{prefix}*.csv")
    files = glob.glob(pattern)
    
    if not files:
        raise FileNotFoundError(f"No dataset files found in {directory} with prefix '{prefix}'")
        
    latest_file = None
    max_version = -1
    
    # Prefix could be 'idx80_OHLCV_quant_dataset_v'
    version_pattern = re.compile(rf"{prefix}(\d+)\.csv$")
    
    for file_path in files:
        filename = os.path.basename(file_path)
        match = version_pattern.search(filename)
        if match:
            version = int(match.group(1))
            if version > max_version:
                max_version = version
                latest_file = file_path
                
    if latest_file is None:
        raise ValueError(f"Could not parse version numbers from files matching {pattern}")
        
    logging.info(f"Detected latest dataset: {latest_file} (Version {max_version})")
    return latest_file, max_version

def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Loads a dataset from the specified file path.
    """
    logging.info(f"Loading dataset from {file_path}...")
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        logging.error(f"Error reading file {file_path}: {e}")
        sys.exit(1)

def save_dataset(df: pd.DataFrame, file_path: str):
    """
    Saves a dataset to the specified file path.
    """
    logging.info(f"Saving dataset to {file_path}...")
    try:
        df.to_csv(file_path, index=False)
        logging.info(f"Successfully saved to {file_path}")
    except Exception as e:
        logging.error(f"Error writing file {file_path}: {e}")
        sys.exit(1)
