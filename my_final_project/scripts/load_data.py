def open_data():
    import sys
    import pandas as pd
    from pathlib import Path
    file_path = Path("data")
    csv_files = list(file_path.glob("*.csv"))
    if len(csv_files) == 0:
        sys.exit("No CSV files found in the 'data' directory.Please, upload the file and try again.")
    elif len(csv_files) > 1:
        sys.exit("Multiple CSV files found in the 'data' directory. Please, keep only one CSV file and try again.")
    df = pd.read_csv(csv_files[0])
    return df