import os
import sys

# Add project root to path so we can import from modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.dataset import load_dataset, save_dataset, get_latest_dataset_version
from modules.fx import fetch_usdidr_rates, add_usdidr_column
from modules.value import compute_value_column
from modules.preview import print_dataset_preview

def main():
    # Define paths
    processed_dir = os.path.join("data", "processed")
    prefix = "idx80_OHLCV_quant_dataset_v"
    
    try:
        input_file, latest_version = get_latest_dataset_version(processed_dir, prefix)
        output_file = os.path.join(processed_dir, f"{prefix}{latest_version + 1}.csv")
        print(f"Found latest dataset: {input_file} (version {latest_version})")
        print(f"Output will be saved to: {output_file}")
    except Exception as e:
        print(f"Error finding dataset: {e}")
        sys.exit(1)
    
    # Process pipeline
    # 1. Load data
    df = load_dataset(input_file)
    
    # 2. Add 'value' column
    df = compute_value_column(df)
    
    # 3. Add 'usdidr' column
    start_date = df['date'].min()
    end_date = df['date'].max()
    df_rates = fetch_usdidr_rates(start_date, end_date)
    df_final = add_usdidr_column(df, df_rates)
    
    # 4. Save data
    save_dataset(df_final, output_file)
    
    # 5. Print dataset preview
    print_dataset_preview(df_final)

if __name__ == "__main__":
    main()
