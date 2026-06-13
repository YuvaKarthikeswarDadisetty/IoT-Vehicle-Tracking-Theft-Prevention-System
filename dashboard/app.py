import streamlit as st
import pandas as pd
import requests

CHANNEL_ID = "3406783"
READ_API = "XTCJBDF4DLDM1MRM"

url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.csv?api_key={READ_API}"

df = pd.read_csv(url)

st.title("🚗 IoT Vehicle Tracking Dashboard")

st.subheader("📍 Latest Location")
st.map(df[['field1', 'field2']].rename(columns={'field1':'lat','field2':'lon'}).tail(1))

st.subheader("📏 Distance")
st.line_chart(df['field3'])

st.subheader("🚦 Status")
st.write(df['field4'].tail(5))