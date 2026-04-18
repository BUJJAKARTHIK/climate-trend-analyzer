import matplotlib.pyplot as plt

def plot_yearly_trend(yearly):
    yearly['temperature'].plot(title="Yearly Temperature Trend")
    plt.savefig("outputs/graphs/yearly_temp.png")
    plt.clf()

def plot_rainfall(yearly):
    yearly['rainfall'].plot(title="Yearly Rainfall Trend", color='green')
    plt.savefig("outputs/graphs/yearly_rain.png")
    plt.clf()

def plot_anomalies(df):
    plt.figure(figsize=(10,5))
    plt.plot(df['date'], df['temperature'], label='Temperature')
    plt.scatter(df[df['anomaly']]['date'],
                df[df['anomaly']]['temperature'],
                color='red', label='Anomaly')
    plt.legend()
    plt.savefig("outputs/graphs/anomalies.png")
    plt.clf()