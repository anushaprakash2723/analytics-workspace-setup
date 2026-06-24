import pandas as pd
import os


def ingest_data(filepath):
    """
    Load data from a CSV file.

    Input:
        filepath (str): Path to CSV file

    Returns:
        Pandas DataFrame containing raw data
    """

    # Read CSV file into a DataFrame
    df = pd.read_csv(filepath)

    return df


def process_data(df):
    """
    Transform raw data into analysis-ready format.

    Input:
        Pandas DataFrame with raw data

    Output:
        Cleaned Pandas DataFrame

    Operations:
        - Remove duplicate rows
        - Fill missing numerical values with median
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values in numeric columns with median
    for col in df.select_dtypes(include=["number"]).columns:
        df[col] = df[col].fillna(df[col].median())

    return df


def output_results(df, output_path):
    """
    Save processed data and print confirmation.

    Input:
        Processed DataFrame
        Output file path

    Output:
        CSV file saved to output path
    """

    # Create output directory if it does not exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save processed data
    df.to_csv(output_path, index=False)

    # Print confirmation messages
    print("Data successfully processed")
    print(f"Rows processed: {len(df)}")
    print(f"Output saved to {output_path}")


if __name__ == "__main__":
    try:
        # Step 1: Load raw data
        data = ingest_data("data/raw/sample.csv")

        # Step 2: Process data
        processed = process_data(data)

        # Step 3: Save output
        output_results(processed, "output/processed.csv")

    except Exception as e:
        print(f"Error: {e}")