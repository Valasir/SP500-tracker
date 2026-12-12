import requests
import pandas as pd

def nacti_data(ticker):
    print("1. Getka na server")
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={ticker}&apikey=YOUR_OWN_API_KEY" #add ur own api ke
    odpoved = requests.get(url)
    if odpoved.status_code == 200:
        print("2. Parsovani json")
        surova_data = odpoved.json()
        ceny = surova_data['Time Series (Daily)']
        print("3. data do Pandas DataFrame")
        df = pd.DataFrame.from_dict(ceny, orient='index')
        df.columns = ['open', 'high', 'low', 'close', 'volume']
        print(df)
        df = df.astype(float)

    else:
        print(f"response status neni 200, ale je: {odpoved.status_code}")
    return df
