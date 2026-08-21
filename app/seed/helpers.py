import pandas as pd


def read_csv(file_path: str):
    
    #Read a CSV file and replace NaN (not a number) values with None.
    

    df = pd.read_csv(
        file_path,
        encoding="utf-8"
    )

    df = df.where(pd.notnull(df), None)

    return df


def convert_dates(df, columns):
    
    #Convert CSV date columns to Python datetime objects.
    

    for column in columns:

        if column in df.columns:

            df[column] = pd.to_datetime(
                df[column],
                format="%m/%d/%Y %H:%M:%S",
                errors="coerce"
            )

            # Convert datetime column to Python objects
            df[column] = df[column].astype(object)

            # Replace NaT with None
            df[column] = df[column].where(pd.notnull(df[column]), None)

    return df