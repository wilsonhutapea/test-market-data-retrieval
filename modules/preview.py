import pandas as pd

def print_dataset_preview(df: pd.DataFrame):
    """
    Prints a preview of the generated dataset to the terminal to help AI agents debug
    and ensure the dataset satisfies the user's needs.
    """
    print("\nbelow is a preview of the generated dataset to help the AI coding agent to debug and make sure the dataset already satisfies the user's needs.\n")
    print("this csv dataset has the following columns:")
    print(",".join(df.columns) + "\n")
    print("these are the first 2 rows of the generated csv dataset:")
    print(df.head(2).to_csv(index=False, header=False).strip() + "\n")
    print("this is the last 2 rows of the generated csv dataset:")
    print(df.tail(2).to_csv(index=False, header=False).strip() + "\n")
