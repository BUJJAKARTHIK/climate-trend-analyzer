from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd

def forecast_temperature(df):
    df = df.copy()
    df['t'] = range(len(df))

    X = df[['t']]
    y = df['temperature']

    model = LinearRegression()
    model.fit(X, y)

    future = pd.DataFrame({
        't': np.arange(len(df), len(df)+12)
    })

    pred = model.predict(future)

    return pred