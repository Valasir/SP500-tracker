import streamlit as st
from api_test import nacti_data

st.title("S&P 500 Tracker")

df = nacti_data()

if df is not None:
    df = df.sort_index(ascending=True)
    df['SMA_5'] = df['close'].rolling(window=5).mean()
    df['SMA_25'] = df['close'].rolling(window=25).mean()

    st.line_chart(df[['close', 'SMA_5', 'SMA_25']])
    st.subheader("Poslední data")
    st.dataframe(df.head())
else:
    st.error("Nepodařilo se načíst data z API.")