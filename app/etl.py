import pandas as pd

def run_etl(file_path):
    """
    Reads data from CSV, cleans it, and applies transformations
    """
    df = pd.read_csv(file_path)

    # Remove rows with missing values
    df.dropna(inplace=True)

    # Business logic: calculate total price
    df["total"] = df["quantity"] * df["price"]

    return df
