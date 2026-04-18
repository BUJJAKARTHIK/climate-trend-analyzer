import pandas as pd
import numpy as np

np.random.seed(42)

dates = pd.date_range(start="2000-01-01", end="2023-12-31", freq='ME')

temperature = []
rainfall = []

for d in dates:
    m = d.month

    if m in [3,4,5]:
        temp = np.random.normal(32, 2)
    elif m in [6,7,8,9]:
        temp = np.random.normal(26, 2)
    else:
        temp = np.random.normal(20, 2)

    if m in [6,7,8,9]:
        rain = np.random.normal(200, 50)
    else:
        rain = np.random.normal(50, 20)

    temperature.append(temp)
    rainfall.append(rain)

df = pd.DataFrame({
    'date': dates,
    'temperature': temperature,
    'rainfall': rainfall
})

# anomalies
idx = np.random.choice(len(df), 10)
df.loc[idx, 'temperature'] += np.random.normal(10, 3, 10)

df.to_csv("data/raw/climate_data.csv", index=False)
print("Dataset created")