
import pandas as pd
from pathlib import Path


def read_file(file_path):

    try:
        file_path = Path(file_path)

        if not file_path.exists():
            print("File not found:", file_path)
            return None

        if file_path.suffix.lower() == ".csv":
            return pd.read_csv(file_path)

        elif file_path.suffix.lower() in (".xlsx", ".xls"):
            return pd.read_excel(file_path)

        elif file_path.suffix.lower() == ".json":
            return pd.read_json(file_path)

        elif file_path.suffix.lower() == ".parquet":
            return pd.read_parquet(file_path)

        else:
            print("File format not supported")
            return None

    except Exception as e:
        print("Error reading file:", e)
        return None


def write_file(df, file_path):

    try:
        file_path = Path(file_path)

        file_path.parent.mkdir(parents=True, exist_ok=True)

        if file_path.suffix.lower() == ".csv":
            df.to_csv(file_path, index=False)

        elif file_path.suffix.lower() == ".xlsx":
            df.to_excel(file_path, index=False)

        elif file_path.suffix.lower() == ".json":
            df.to_json(file_path, orient="records", indent=4)

        elif file_path.suffix.lower() == ".parquet":
            df.to_parquet(file_path, index=False)

        else:
            print("File format not supported")
            return False

        print("File successfully saved!")
        return True

    except Exception as e:
        print("Error writing file:", e)
        return False


def update_file(file_path, key_column, key_value, update_data):

    try:
        df = read_file(file_path)

        if df is None:
            return False

        if key_column not in df.columns:
            print(f"{key_column} column not found")
            return False

        for column in update_data:
            if column not in df.columns:
                print(f"{column} column not found")
                return False

        mask = df[key_column].astype(str) == str(key_value)

        if not mask.any():
            print("Record not found!")
            return False

        for column, value in update_data.items():
            df.loc[mask, column] = value

        return write_file(df, file_path)

    except Exception as e:
        print("Update Error:", e)
        return False
