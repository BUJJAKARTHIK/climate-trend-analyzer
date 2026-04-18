from src.data_loader import load_data
from src.preprocessing import preprocess
from src.analysis import trend_analysis
from src.anomaly import detect_anomalies
from src.forecast import forecast_temperature
from src.visualization import *

df = load_data("data/raw/climate_data.csv")
df = preprocess(df)

yearly = trend_analysis(df)
df = detect_anomalies(df)

forecast = forecast_temperature(df)

plot_yearly_trend(yearly)
plot_rainfall(yearly)
plot_anomalies(df)

yearly.to_csv("outputs/yearly.csv")
df.to_csv("outputs/final.csv")

print("Project Completed")