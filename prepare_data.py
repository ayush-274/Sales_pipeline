import pandas as pd
import os

# --- Configuration ---
# Path to your single, large source CSV file.
# Place the original 'superstore_sales.csv' in the project's root folder.
SOURCE_CSV_PATH = 'data/train.csv' 
# The directory where the split CSVs will be saved.
OUTPUT_DIR = os.path.join('data', 'raw')

def split_csv_by_month(source_path, output_dir):
    """
    Reads a single CSV file, processes the date column, and splits it into
    multiple CSV files, one for each month.
    """
    print(f"Reading the source file: {source_path}")
    
    # Ensure the output directory exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")

    # Read the entire CSV into a DataFrame
    try:
        df = pd.read_csv(source_path)
    except FileNotFoundError:
        print(f"Error: The file was not found at {source_path}")
        print("Please make sure the 'superstore_sales.csv' is in the project root directory.")
        return

    # --- This is the key part ---
    # 1. Convert the 'Order Date' column to a proper datetime object.
    #    pandas is smart and can usually infer the format automatically.
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')

    # 2. Group the DataFrame by year and month
    #    df['Order Date'].dt.to_period('M') creates a monthly period (e.g., '2025-09')
    #    which we can use for grouping.
    grouped = df.groupby(df['Order Date'].dt.to_period('M'))
    
    print("Splitting the file into monthly chunks...")

    # 3. Iterate over each group (each month) and save it as a new CSV
    for period, group_df in grouped:
        # Create a clean filename like 'sales_2025_09.csv'
        file_name = f"sales_{period.year}_{period.month:02d}.csv"
        output_path = os.path.join(output_dir, file_name)
        
        print(f"  -> Writing {output_path}")
        
        # Save the group to its own CSV file, without the pandas index
        group_df.to_csv(output_path, index=False)
        
    print("\nSplitting complete!")
    print(f"All monthly CSV files have been saved to the '{output_dir}' directory.")


if __name__ == "__main__":
    split_csv_by_month(SOURCE_CSV_PATH, OUTPUT_DIR)