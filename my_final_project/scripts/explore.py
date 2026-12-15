
def explore_data():
    import pandas as pd
    import sys
    from load_data import open_data
    df = open_data()
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.empty:
        sys.exit("There are no numeric columns in the DataFrame to analyze.")
    else:
        random_col = numeric_df.sample(n=1, axis='columns').columns[0]
    shape = df.shape             
    types = df.dtypes             
    head = df.round(2).head(10)            
    missing_values = df.isna().sum()       
    unique_categories = df[random_col].unique()
    if shape[0] == 0:
        sys.exit("The DataFrame is empty. Please check the CSV file.")
    elif shape[0] < 2:
        sys.exit("The DataFrame has too few rows to analyze. Please check the CSV file.")
    elif shape[1] <= 2:
        sys.exit("The DataFrame has too few columns to analyze. Please check the CSV file.") 
    with open ('results/DataFrame_summary.txt', 'w') as out:
        out.write(f"Shape of the DataFrame: {shape}\nData types in columns:\n{types}\n\nFirst 10 rows of the DataFrame:\n{head}\n\nMissing values in each column:\n{missing_values}\n\nExample of unique categories (int,{random_col}):\n{unique_categories}")
    print("DataFrame summary has been saved as txt file. Please check the 'results' directory.")

