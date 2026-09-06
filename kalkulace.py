import streamlit as st
from datetime import datetime
from api_test import nacti_data
from vynosnost import ziskej_sezonni_vynos
import pandas as pd
import numpy as np
import calendar


st.title("S&P 500 Tracker")
ticker = st.selectbox("Vyber aktivum", ["SPY", "IBM", "MSFT"])
df = nacti_data(ticker)
df.index = pd.to_datetime(df.index)
aktualni_rok = datetime.now().year
aktualni_mesic = datetime.now().month
data_tento_mesic = df[(df.index.year == aktualni_rok) & (df.index.month == aktualni_mesic)]
if not data_tento_mesic.empty:
    pocatecni_cena1 = data_tento_mesic['close'].iloc[0]
else:
    pocatecni_cena1 = df['close'].iloc[-1]

vynos_mesice, uspesnost_mesice = ziskej_sezonni_vynos(aktualni_mesic)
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
        vynos, uspesnost = ziskej_sezonni_vynos(mesic)
        aktualni_predikce_cena = aktualni_predikce_cena * (1 + (vynos / 100))
        
        posledni_den = calendar.monthrange(aktualni_rok, mesic)[1]
        datum_konec_mesice = pd.to_datetime(f"{aktualni_rok}-{mesic:02d}-{posledni_den}")
        
        df.loc[datum_konec_mesice, 'predikce'] = aktualni_predikce_cena


    st.line_chart(df[["close", "SMA_5", "SMA_25", "predikce"]])
    st.metric(label="Počáteční cena aktuálního měsíce", value=pocatecni_cena1)
    st.metric(label="Predikovaná cena na konci měsíce", value=predikce)
else:
    st.error("Nepodařilo se načíst data z API.")

# --- KROK 1: Příprava volatility ---
st.divider()
st.subheader("Monte Carlo Simulace (100 scénářů do konce roku)")

# Očištění dat: Předchozí kód přidal do tabulky budoucí měsíce, kde cena chybí (je NaN).
# Pro výpočet Monte Carla i volatility musíme vzít jen skutečnou uzavřenou historii.
cista_historie = df['close'].dropna()

# Spočítáme historickou volatilitu z očištěných dat
denni_zmeny = cista_historie.pct_change().dropna()
mesicni_volatilita = denni_zmeny.std() * np.sqrt(21)

# --- KROK 2: Nastavení proměnných ---
pocet_simulaci = st.number_input("Zadej počet simulací pro Monte Carlo:", min_value=10, max_value=2000, value=100, step=10)
posledni_cena = cista_historie.iloc[-1]  # Nyní bezpečně vezme poslední ZNÁMOU cenu (např. 31. srpna)
posledni_datum = cista_historie.index[-1] # A její správné datum

vsechny_scenare = {}
datuma_cesty = []

# --- KROK 3: Hlavní výpočetní cyklus ---
for i in range(pocet_simulaci):
    cena_v_simulaci = posledni_cena
    cesta_ceny = [cena_v_simulaci]
    datuma_cesty = [posledni_datum] 
    
    for mesic in range(aktualni_mesic, 13):
        vynos, uspesnost = ziskej_sezonni_vynos(mesic)
        
        hod = np.random.randint(1, pocet_simulaci + 1)
        sum_trhu = np.random.normal(0, mesicni_volatilita)
        
        if hod <= uspesnost:
            cena_v_simulaci = cena_v_simulaci * (1 + (abs(vynos) / 100) + sum_trhu)
        else:
            cena_v_simulaci = cena_v_simulaci * (1 - (abs(vynos) / 100) + sum_trhu)
            
        posledni_den = calendar.monthrange(aktualni_rok, mesic)[1]
        datum_konec_mesice = pd.to_datetime(f"{aktualni_rok}-{mesic:02d}-{posledni_den}")
        
        cesta_ceny.append(cena_v_simulaci)
        datuma_cesty.append(datum_konec_mesice)

    vsechny_scenare[f'Scénář {i+1}'] = cesta_ceny

# --- KROK 4: Sestavení tabulky a vykreslení grafu ---
df_simulace = pd.DataFrame(vsechny_scenare, index=datuma_cesty)
st.line_chart(df_simulace)