import streamlit as st
from datetime import datetime
from api_test import nacti_data
from vynosnost import ziskej_sezonni_vynos
import pandas as pd
import calendar


st.title("S&P 500 Tracker")
ticker = st.selectbox("Vyber aktivum", ["SPY", "IBM", "MSFT"])
df = nacti_data(ticker)
df.index = pd.to_datetime(df.index)
aktualni_rok = datetime.now().year
aktualni_mesic = datetime.now().month
data_tento_mesic = df[(df.index.year == aktualni_rok) & (df.index.month == aktualni_mesic)]
pocatecni_cena1 = data_tento_mesic['close'].iloc[0]

vynos_mesice = ziskej_sezonni_vynos(aktualni_mesic)
predikce = pocatecni_cena1 * (1 + (vynos_mesice / 100))




if not data_tento_mesic.empty:
    # Ujistíme se, že jdou dny od 1. do posledního
    data_tento_mesic = data_tento_mesic.sort_index(ascending=True)
    
    pocatecni_cena = data_tento_mesic['close'].iloc[0]
    pocatecni_datum = data_tento_mesic.index[0].strftime('%d.%m.%Y')
    
    print(f"Start měsíce ({pocatecni_datum}): ${pocatecni_cena}")
    print(f"Predikce na konec měsíce: ${predikce}")

if df is not None:
    df = df.sort_index(ascending=True)
    df['SMA_5'] = df['close'].rolling(window=5).mean()
    df['SMA_25'] = df['close'].rolling(window=25).mean()
    df['SMN_50'] = df['close'].rolling(window=50).mean()

    df['predikce'] = df['close']
    posledni_cena = df['close'].iloc[-1]
    posledni_datum = df.index[-1]
    aktualni_predikce_cena = posledni_cena

    for mesic in range(aktualni_mesic, 13):
        vynos = ziskej_sezonni_vynos(mesic)
        aktualni_predikce_cena = aktualni_predikce_cena * (1 + (vynos / 100))
        
        posledni_den = calendar.monthrange(aktualni_rok, mesic)[1]
        datum_konec_mesice = pd.to_datetime(f"{aktualni_rok}-{mesic:02d}-{posledni_den}")
        
        df.loc[datum_konec_mesice, 'predikce'] = aktualni_predikce_cena


    st.line_chart(df[["close", "SMA_5", "SMA_25", "predikce"]])
    st.metric(label="Počáteční cena aktulalního měsíce", value=pocatecni_cena)
    st.metric(label="Predikovaná cena na konci měsíce", value=predikce)
else:
    st.error("Nepodařilo se načíst data z API.")

