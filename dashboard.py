import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time

# ==============================
# CONFIG
# ==============================
CHANNEL_ID = "3406783"
READ_API_KEY = "XTCJBDF4DLDM1MRM"

URL = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.csv?api_key={READ_API_KEY}"

# ==============================
# AUTO REFRESH (MANUAL)
# ==============================
st.set_page_config(layout="wide")
st.title("🚗 IoT Vehicle Tracking Dashboard")

# Refresh button
if st.button("🔄 Refresh Data"):
    st.rerun()

# ==============================
# LOAD DATA
# ==============================
def load_data():
    df = pd.read_csv(URL)
    df['created_at'] = pd.to_datetime(df['created_at'])
    return df

df = load_data()

# ==============================
# LATEST DATA
# ==============================
latest = df.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

col1.metric("📍 Latitude", latest['field1'])
col2.metric("📍 Longitude", latest['field2'])
col3.metric("📏 Distance (km)", latest['field3'])
col4.metric("🚨 Status", latest['field4'])

# ==============================
# RAW DATA
# ==============================
st.subheader("📊 Live Data")
st.dataframe(df.tail(10))

# ==============================
# DISTANCE GRAPH
# ==============================
st.subheader("📈 Distance from Safe Zone")

plt.figure()
plt.plot(df['created_at'], df['field3'], marker='o')
plt.xlabel("Time")
plt.ylabel("Distance (km)")
plt.xticks(rotation=45)
st.pyplot(plt)

# ==============================
# STATUS GRAPH
# ==============================
st.subheader("🚨 Status Distribution")

status_counts = df['field4'].value_counts()
st.bar_chart(status_counts)

# ==============================
# MAP
# ==============================
st.subheader("🗺️ Live Location")

map_df = df[['field1', 'field2']].rename(columns={
    'field1': 'lat',
    'field2': 'lon'
})

st.map(map_df)