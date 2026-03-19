Instructions for AI coding agents working in this workspace.

This file defines environment setup, coding standards, and project conventions to ensure consistent behavior across all automated agents.

1. Environment Setup

Before running any Python commands, always activate the virtual environment (venv).

Example:

source venv/bin/activate

Or on Windows:

venv\Scripts\activate

After activation, install dependencies if needed:

pip install -r requirements.txt

All Python commands should be executed inside the virtual environment.

2. Project Purpose

This workspace is used to build quantitative trading datasets and research tools, primarily for Indonesian stock market data (IDX).

Typical tasks include:

Fetching financial data

Cleaning datasets

Adding derived features

Preparing datasets for backtesting

Running quantitative research scripts

3. Dataset Conventions

Datasets typically follow this structure:

Columns:

date
ticker
open
high
low
close
volume

Additional derived columns may include:

usdidr
value

Where:

usdidr = IDR value of 1 USD on that date

value = rupiah trading value

value = volume * close

Datasets are versioned sequentially:

Example:

dataset_v1.csv
dataset_v2.csv
dataset_v3.csv

Each processing step produces a new dataset version instead of modifying previous files.

4. Code Organization

Write modular Python code.

Reusable logic should be placed in modules instead of scripts.

Example structure:

process_usdidr.py
compute_features.py
fetch_data.py
pipeline_build_dataset.py

Rules:

Reusable logic → functions inside modules

Scripts → only orchestrate workflows

Avoid writing long monolithic scripts

Example usage:

from process_usdidr import add_usdidr_column
5. Python Coding Standards

Follow these best practices:

Use pandas for data processing
import pandas as pd
Write small reusable functions

Example:

def compute_value_column(df):
    df["value"] = df["volume"] * df["close"]
    return df
Include comments explaining logic

Assume the project owner is a beginner Python programmer.

Code should prioritize clarity over cleverness.

6. Data Source Conventions

Financial data is typically fetched from:

Yahoo Finance

Using the library:

yfinance

Example ticker:

USD/IDR exchange rate → IDR=X

Agents should:

Handle missing data

Align dates properly

Use forward-fill when appropriate

7. Error Handling

Basic error handling should always be included when:

Downloading data

Reading files

Writing files

Example:

try:
    df = pd.read_csv(file_path)
except Exception as e:
    print(f"Error reading file: {e}")
8. Output Files

When processing datasets:

Never overwrite the original file

Always produce a new version

Example:

input:  dataset_v3.csv
output: dataset_v4.csv
9. Code Quality Expectations

AI agents should:

Write readable code

Avoid unnecessary complexity

Use descriptive variable names

Add comments where logic may be unclear

Prefer:

compute_value_column()

Instead of:

calc()
10. When Unsure

If requirements are unclear:

Do not guess silently

Ask for clarification

Or implement a reasonable default and clearly document it in comments.