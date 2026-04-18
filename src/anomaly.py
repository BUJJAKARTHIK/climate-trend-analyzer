import numpy as np

def detect_anomalies(df):
    temp_mean = df['temperature'].mean()
    temp_std = df['temperature'].std()

    df['z_score'] = (df['temperature'] - temp_mean) / temp_std

    df['anomaly'] = df['z_score'].abs() > 2

    return df