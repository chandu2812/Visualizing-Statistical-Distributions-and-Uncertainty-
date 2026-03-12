import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):

    # remove duplicates
    df = df.drop_duplicates()

    # fill missing numeric values
    numeric_cols = df.select_dtypes(include="number").columns

    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

    return df