import pandas as pd

def preprocess(df):
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')

    # Forward fill missing values (UPDATED FIX)
    df.ffill(inplace=True)

    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month

    return df