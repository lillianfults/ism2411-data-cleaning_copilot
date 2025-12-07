# src/data_cleaning.py
#purpose: This module provides functions to clean and preprocess raw data files.


# Load raw data
#Do this because: We need to read the data from a CSV file into a DataFrame for processing.
def load_data(file_path: str):
    """Load data from a CSV file into a DataFrame."""
    import pandas as pd
    return pd.read_csv(file_path)
# Clean column names
#Do this because: Standardizing column names helps avoid issues during data manipulation.
def clean_column_names(df):
    """Clean and standardize column names in the DataFrame."""
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace(r'[^\w\s]', '', regex=True)
    return df
# Handle missing values
#Do this because: Missing values can lead to inaccurate analyses and need to be addressed.
def handle_missing_values(df, strategy='mean'):
    """Handle missing values in the DataFrame using the specified strategy."""
    import pandas as pd
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        if strategy == 'mean':
            df[col].fillna(df[col].mean(), inplace=True)
        elif strategy == 'median':
            df[col].fillna(df[col].median(), inplace=True)
        elif strategy == 'mode':
            df[col].fillna(df[col].mode()[0], inplace=True)
    return df   
# Remove invalid rows
#Do this because: Invalid data can skew results and should be removed for accurate analysis.
def remove_invalid_rows(df):
    """Remove rows with invalid data (e.g., negative values in numeric columns)."""
    import pandas as pd
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        df = df[df[col] >= 0]
    return df   
# complete data cleaning pipeline
#Do this because: A complete pipeline ensures all necessary cleaning steps are applied in sequence.
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_cleaned.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
    
