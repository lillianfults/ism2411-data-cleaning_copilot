import pandas as pd






def load_data(file_path: str):
    """Load data from a CSV file."""
    import pandas as pd
    return pd.read_csv(file_path)
def clean_column_names(df):
    """Clean column names by stripping whitespace and converting to lowercase."""
    df.columns = df.columns.str.strip().str.lower()
    return df
def handle_missing_values(df, strategy='mean'):
    """Handle missing values in the DataFrame."""
    if strategy == 'mean':
        return df.fillna(df.mean())
    elif strategy == 'median':
        return df.fillna(df.median())
    elif strategy == 'drop':
        return df.dropna()
    else:
        raise ValueError("Unsupported strategy. Use 'mean', 'median', or 'drop'.")
def remove_invalid_rows(df):
    """Remove rows with invalid data (e.g., negative values in numeric columns)."""
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        df = df[df[col] >= 0]
    return df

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

