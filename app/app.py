import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🌍 Climate Trend Analyzer Dashboard")

# Load data
df = pd.read_csv("outputs/final.csv")

df['date'] = pd.to_datetime(df['date'])

# Sidebar filters
st.sidebar.header("Filters")

year = st.sidebar.selectbox(
    "Select Year",
    sorted(df['year'].unique())
)

filtered_df = df[df['year'] == year]

# -----------------------
# Temperature Trend
# -----------------------
st.subheader("📈 Temperature Trend")

fig1, ax1 = plt.subplots()
ax1.plot(filtered_df['date'], filtered_df['temperature'])
ax1.set_title("Temperature Over Time")
st.pyplot(fig1)

# -----------------------
# Rainfall Trend
# -----------------------
st.subheader("🌧️ Rainfall Trend")

fig2, ax2 = plt.subplots()
ax2.plot(filtered_df['date'], filtered_df['rainfall'], color='green')
ax2.set_title("Rainfall Over Time")
st.pyplot(fig2)

# -----------------------
# Anomalies
# -----------------------
st.subheader("🚨 Anomaly Detection")

fig3, ax3 = plt.subplots()
ax3.plot(df['date'], df['temperature'], label='Temperature')

anomalies = df[df['anomaly'] == True]

ax3.scatter(anomalies['date'], anomalies['temperature'], color='red', label='Anomaly')

ax3.legend()
st.pyplot(fig3)

# -----------------------
# Forecast
# -----------------------
st.subheader("🔮 Temperature Forecast (Next Months)")

import numpy as np
from sklearn.linear_model import LinearRegression

df['t'] = range(len(df))
model = LinearRegression()
model.fit(df[['t']], df['temperature'])

future = pd.DataFrame({'t': np.arange(len(df), len(df)+12)})
forecast = model.predict(future)

fig4, ax4 = plt.subplots()
ax4.plot(range(len(df)), df['temperature'], label='Actual')
ax4.plot(range(len(df), len(df)+12), forecast, label='Forecast')
ax4.legend()

st.pyplot(fig4)

# -----------------------
# Data Preview
# -----------------------
st.subheader("📊 Data Preview")
st.dataframe(filtered_df.head())