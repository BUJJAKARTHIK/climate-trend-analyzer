import pandas as pd

def trend_analysis(df):
    yearly = df.groupby('year').agg({
        'temperature': 'mean',
        'rainfall': 'mean'
    })
    return yearly

def monthly_analysis(df):
    monthly = df.groupby('month').agg({
        'temperature': 'mean',
        'rainfall': 'mean'
    })
    return monthly