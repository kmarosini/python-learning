# 📚 ETL Referentni vodič - Najčešće metode i funkcije

Quick reference guide za Python biblioteke korištene u ETL procesima.

---

## 📦 Pandas - Osnove

### Kreiranje DataFrameova

```python
import pandas as pd

# Iz dictionary-ja
df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})

# Iz liste dictionary-ja
df = pd.DataFrame([
    {'ime': 'Ana', 'grad': 'Zagreb'},
    {'ime': 'Marko', 'grad': 'Split'}
])

# Prazan DataFrame
df = pd.DataFrame()
```

### Osnovna inspekcija

```python
df.head(n)          # Prvih n redaka (default: 5)
df.tail(n)          # Zadnjih n redaka
df.info()           # Informacije o tipovima i memoriji
df.describe()       # Statistika za numeričke stupce
df.shape            # (broj_redaka, broj_stupaca)
df.columns          # Lista naziva stupaca
df.dtypes           # Tipovi podataka po stupcu
df.nunique()        # Broj jedinstvenih vrijednosti po stupcu
len(df)             # Broj redaka
```

---

## 🔍 Extract - Učitavanje podataka

### CSV

```python
# Osnovno čitanje
df = pd.read_csv('datoteka.csv')

# S opcijama
df = pd.read_csv(
    'datoteka.csv',
    sep=';',                    # Separator (default: ',')
    encoding='utf-8',           # Encoding
    header=0,                   # Redak s nazivima (0 = prvi)
    names=['A', 'B', 'C'],      # Custom nazivi stupaca
    usecols=['A', 'B'],         # Učitaj samo određene stupce
    skiprows=2,                 # Preskoči n redaka
    nrows=100,                  # Učitaj samo n redaka
    na_values=['NA', 'null']    # Dodatne NaN vrijednosti
)
```

### Excel

```python
# Osnovano čitanje
df = pd.read_excel('datoteka.xlsx')

# S opcijama
df = pd.read_excel(
    'datoteka.xlsx',
    sheet_name='Sheet1',        # Naziv sheet-a (ili index)
    header=0,                   # Redak s nazivima
    usecols='A:C',              # Stupci (Excel notacija)
    skiprows=2                  # Preskoči redake
)

# Svi sheet-ovi odjednom
all_sheets = pd.read_excel('datoteka.xlsx', sheet_name=None)
df1 = all_sheets['Sheet1']
df2 = all_sheets['Sheet2']
```

### JSON

```python
import json

# Pandas read_json
df = pd.read_json('datoteka.json')

# S opcijama
df = pd.read_json(
    'datoteka.json',
    orient='records',           # Format JSONa
    encoding='utf-8'
)

# Python json modul
with open('datoteka.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Pretvori u DataFrame
df = pd.DataFrame(data)
df = pd.DataFrame(data['korisnici'])  # Ako je nested
```

### Web scraping - Requests

```python
import requests

# GET zahtjev
response = requests.get('https://example.com')

# Provjeri status
if response.status_code == 200:
    html = response.content
    text = response.text

# S parametrima
params = {'limit': 10, 'page': 1}
response = requests.get('https://api.example.com/data', params=params)

# API - JSON odgovor
response = requests.get('https://api.example.com/users')
data = response.json()  # Automatski parsira JSON
df = pd.DataFrame(data)

# POST zahtjev
data = {'username': 'user', 'password': 'pass'}
response = requests.post('https://api.example.com/login', json=data)
```

### Autorizacija u Requests

```python
# 1. API Key u headeru
headers = {'Authorization': 'Bearer YOUR_API_KEY'}
response = requests.get('https://api.example.com/data', headers=headers)

# 2. API Key kao parametar
params = {'api_key': 'YOUR_API_KEY', 'limit': 10}
response = requests.get('https://api.example.com/data', params=params)

# 3. Basic Authentication
from requests.auth import HTTPBasicAuth
response = requests.get(
    'https://api.example.com/data',
    auth=HTTPBasicAuth('username', 'password')
)

# Ili kraće:
response = requests.get(
    'https://api.example.com/data',
    auth=('username', 'password')
)

# 4. Bearer Token
headers = {'Authorization': f'Bearer {access_token}'}
response = requests.get('https://api.example.com/data', headers=headers)

# 5. Custom headers
headers = {
    'Authorization': 'Token YOUR_TOKEN',
    'X-API-Key': 'YOUR_API_KEY',
    'User-Agent': 'MyApp/1.0'
}
response = requests.get('https://api.example.com/data', headers=headers)

# 6. OAuth 2.0 (primjer)
# Prvo dobij token
token_response = requests.post(
    'https://api.example.com/oauth/token',
    data={
        'grant_type': 'client_credentials',
        'client_id': 'YOUR_CLIENT_ID',
        'client_secret': 'YOUR_CLIENT_SECRET'
    }
)
access_token = token_response.json()['access_token']

# Koristi token za API pozive
headers = {'Authorization': f'Bearer {access_token}'}
response = requests.get('https://api.example.com/data', headers=headers)

# 7. Session s autentifikacijom (za više zahtjeva)
session = requests.Session()
session.headers.update({'Authorization': 'Bearer YOUR_TOKEN'})

# Svi zahtjevi kroz session koriste isti token
response1 = session.get('https://api.example.com/users')
response2 = session.get('https://api.example.com/products')
```

### Praktični primjeri autorizacije

```python
# GitHub API
headers = {
    'Authorization': f'token {github_token}',
    'Accept': 'application/vnd.github.v3+json'
}
response = requests.get('https://api.github.com/user', headers=headers)
user_data = response.json()

# OpenWeatherMap API
api_key = 'YOUR_API_KEY'
params = {
    'q': 'Zagreb',
    'appid': api_key,
    'units': 'metric'
}
response = requests.get('https://api.openweathermap.org/data/2.5/weather', params=params)
weather = response.json()

# REST API s Basic Auth
response = requests.get(
    'https://api.example.com/data',
    auth=('username', 'password'),
    headers={'Content-Type': 'application/json'}
)

# Provjera status koda i error handling
if response.status_code == 200:
    data = response.json()
elif response.status_code == 401:
    print("❌ Autorizacija neuspješna - provjeri token/credentials")
elif response.status_code == 403:
    print("❌ Zabranjen pristup - nemaš dozvolu")
elif response.status_code == 429:
    print("⚠️ Rate limit dosegnut - pričekaj prije novog zahtjeva")
else:
    print(f"❌ Greška: {response.status_code}")
```

### Web scraping - BeautifulSoup

```python
from bs4 import BeautifulSoup
from io import StringIO

# Parsiraj HTML
soup = BeautifulSoup(html, 'html.parser')

# Pronađi elemente
element = soup.find('div', class_='container')     # Prvi element
svi = soup.find_all('div', class_='item')          # Svi elementi

# Pronađi elemente (preko CSS selectora)
element = soup.find('div.container')     # Prvi element
svi = soup.find_all('div.item')          # Svi elementi

# Tablice
tablice = soup.find_all('table')
tablica = tablice[0]

# Pretvori u DataFrame
df = pd.read_html(StringIO(str(tablica)))[0]
```

---

## 🔄 Transform - Obrada podataka

### Filtriranje

```python
# Jednostavan filter
df[df['stupac'] > 10]
df[df['grad'] == 'Zagreb']

# Više uvjeta (AND)
df[(df['godine'] > 25) & (df['grad'] == 'Zagreb')]

# Više uvjeta (OR)
df[(df['grad'] == 'Zagreb') | (df['grad'] == 'Split')]

# isin() - provjera u listi
df[df['grad'].isin(['Zagreb', 'Split', 'Rijeka'])]

# Negacija
df[~df['grad'].isin(['Zagreb'])]
df[df['godine'] != 30]
```

### Sortiranje

```python
# Uzlazno
df.sort_values('stupac')

# Silazno
df.sort_values('stupac', ascending=False)

# Po više stupaca
df.sort_values(['stupac1', 'stupac2'], ascending=[True, False])

# In-place (mijenja originalni DF)
df.sort_values('stupac', inplace=True)
```

### Odabir stupaca i redaka

```python
# Jedan stupac (Series)
df['ime']

# Više stupaca (DataFrame)
df[['ime', 'prezime', 'grad']]

# Odabir redaka po index-u
df.loc[0]              # Redak s index-om 0
df.loc[0:5]            # Redovi 0-5
df.loc[0, 'ime']       # Specifična ćelija

# Odabir po poziciji
df.iloc[0]             # Prvi redak
df.iloc[0:5]           # Prvih 5 redaka
df.iloc[0, 0]          # Prva ćelija
```

### Nedostajući podaci (NaN)

```python
# Provjera
df.isnull()            # Boolean DataFrame
df.isnull().sum()      # Broj NaN po stupcu
df.isnull().sum().sum()  # Ukupno NaN

# Uklanjanje
df.dropna()            # Ukloni redove s bilo kojim NaN
df.dropna(how='all')   # Ukloni samo potpuno prazne redove
df.dropna(subset=['A', 'B'])  # Ukloni gdje su A ili B NaN

# Popunjavanje
df.fillna(0)           # Popuni s 0
df.fillna({'A': 0, 'B': -1})  # Različite vrijednosti po stupcu
df.fillna(method='ffill')     # Forward fill
df.fillna(method='bfill')     # Backward fill

# Popuni s prosjekom/medijanom
df['stupac'].fillna(df['stupac'].mean())
df['stupac'].fillna(df['stupac'].median())
```

### Duplikati

```python
# Provjera
df.duplicated()        # Boolean Series
df.duplicated().sum()  # Broj duplikata

# Prikaz duplikata
df[df.duplicated(keep=False)]

# Uklanjanje
df.drop_duplicates()
df.drop_duplicates(subset=['ime', 'email'])  # Po specifičnim stupcima
df.drop_duplicates(keep='first')   # Zadrži prvi
df.drop_duplicates(keep='last')    # Zadrži zadnji
```

### String operacije

```python
# Sve operacije rade na cijelom stupcu
df['stupac'].str.lower()        # Malo slovo
df['stupac'].str.upper()        # Veliko slovo
df['stupac'].str.title()        # Kapitalizacija
df['stupac'].str.strip()        # Ukloni whitespace
df['stupac'].str.replace('a', 'b')  # Zamijeni
df['stupac'].str.contains('text')   # Sadrži (Boolean)
df['stupac'].str.startswith('A')    # Počinje s
df['stupac'].str.endswith('Z')      # Završava s
df['stupac'].str.len()          # Duljina stringa
df['stupac'].str.split(' ')     # Razdvoji string
```

### Dodavanje/mijenjanje stupaca

```python
# Dodaj novi stupac
df['novi_stupac'] = 0
df['novi'] = df['A'] + df['B']

# Apply funkciju
df['kategorija'] = df['broj'].apply(lambda x: 'velik' if x > 100 else 'mali')

# Apply vlastitu funkciju
def kategorija(x):
    if x < 10: return 'mali'
    elif x < 50: return 'srednji'
    else: return 'velik'

df['kat'] = df['broj'].apply(kategorija)

# Map dictionary
mapping = {'M': 'Muško', 'Ž': 'Žensko'}
df['spol_tekst'] = df['spol'].map(mapping)

# Preimenovanje stupaca
df.rename(columns={'staro': 'novo'}, inplace=True)
df.columns = ['novi1', 'novi2', 'novi3']
```

### Grupiranje i agregacija

```python
# Osnovno grupiranje
df.groupby('grad')['bodovi'].mean()
df.groupby('grad')['bodovi'].sum()

# Više agregacija
df.groupby('grad')['bodovi'].agg(['count', 'mean', 'sum', 'min', 'max'])

# Različite agregacije za različite stupce
df.groupby('grad').agg({
    'bodovi': ['mean', 'sum'],
    'godine': ['min', 'max']
})

# Grupiranje po više stupaca
df.groupby(['grad', 'spol'])['bodovi'].mean()

# Reset index nakon grupiranja
df.groupby('grad')['bodovi'].mean().reset_index()
```

### Spajanje DataFrameova

```python
# Merge (SQL-style JOIN)
pd.merge(df1, df2, on='id')  # Inner join
pd.merge(df1, df2, on='id', how='left')   # Left join
pd.merge(df1, df2, on='id', how='right')  # Right join
pd.merge(df1, df2, on='id', how='outer')  # Outer join

# Različiti nazivi stupaca
pd.merge(df1, df2, left_on='id1', right_on='id2')

# Concat (dodavanje redova/stupaca)
pd.concat([df1, df2])  # Vertikalno (redovi)
pd.concat([df1, df2], axis=1)  # Horizontalno (stupci)
pd.concat([df1, df2], ignore_index=True)  # Reset index
```

### Pivot i reshape

```python
# Pivot tablica
df.pivot_table(
    values='prodaja',
    index='grad',
    columns='proizvod',
    aggfunc='sum',
    fill_value=0
)

# Melt (široki → dugi format)
df.melt(
    id_vars=['id', 'ime'],
    value_vars=['2023', '2024'],
    var_name='godina',
    value_name='vrijednost'
)
```

---

## 💾 Load - Spremanje podataka

### CSV

```python
# Osnovno spremanje
df.to_csv('datoteka.csv', index=False)

# S opcijama
df.to_csv(
    'datoteka.csv',
    sep=';',                    # Separator
    encoding='utf-8',           # Encoding
    index=False,                # Bez index stupca
    header=True,                # Uključi nazive stupaca
    columns=['A', 'B'],         # Samo određeni stupci
    na_rep='NULL'               # Kako prikazati NaN
)
```

### Excel

```python
# Jedan sheet
df.to_excel('datoteka.xlsx', index=False, sheet_name='Data')

# Više sheet-ova
with pd.ExcelWriter('datoteka.xlsx') as writer:
    df1.to_excel(writer, sheet_name='Sheet1', index=False)
    df2.to_excel(writer, sheet_name='Sheet2', index=False)
    df3.to_excel(writer, sheet_name='Sheet3', index=False)
```

### JSON

```python
# Osnovno
df.to_json('datoteka.json', orient='records', indent=2, force_ascii=False)

# Različiti formati
df.to_json('data.json', orient='records')  # Lista objekata
df.to_json('data.json', orient='index')    # Index kao key
df.to_json('data.json', orient='columns')  # Stupci kao keys
df.to_json('data.json', orient='values')   # Samo vrijednosti

# Python json modul
import json

data = {'metadata': {...}, 'data': df.to_dict('records')}
with open('output.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
```

### SQLite

```python
import sqlite3

# Otvori/kreiraj bazu
conn = sqlite3.connect('baza.db')

# Spremi DataFrame
df.to_sql('tablica', conn, if_exists='replace', index=False)
# if_exists: 'fail', 'replace', 'append'

# Čitaj iz baze
df = pd.read_sql('SELECT * FROM tablica', conn)
df = pd.read_sql('SELECT * FROM tablica WHERE grad = "Zagreb"', conn)

# Zatvori konekciju
conn.close()
```

### Ostali formati

```python
# Parquet
df.to_parquet('datoteka.parquet', index=False)
df = pd.read_parquet('datoteka.parquet')

# HTML
df.to_html('datoteka.html', index=False)

# Markdown
df.to_markdown('datoteka.md', index=False)
```

---

## 📊 Statistika i agregacija

### Osnovne statistike

```python
df['stupac'].count()    # Broj ne-NaN vrijednosti
df['stupac'].sum()      # Suma
df['stupac'].mean()     # Aritmetička sredina
df['stupac'].median()   # Medijan
df['stupac'].std()      # Standardna devijacija
df['stupac'].var()      # Varijanca
df['stupac'].min()      # Minimum
df['stupac'].max()      # Maximum
df['stupac'].quantile(0.25)  # Kvartili

# Za cijeli DataFrame
df.describe()           # Sve statistike odjednom
df.sum()                # Suma po stupcima
df.mean()               # Prosjek po stupcima
```

### Brojanje vrijednosti

```python
df['stupac'].value_counts()           # Frekvencija vrijednosti
df['stupac'].value_counts(normalize=True)  # Postoci
df['stupac'].value_counts(ascending=True)  # Sortirano uzlazno
df['stupac'].nunique()                # Broj jedinstvenih
df['stupac'].unique()                 # Lista jedinstvenih
```

---

## 🔧 Korisni trikovi

### Postavljanje tipova podataka

```python
# Promijeni tip
df['stupac'] = df['stupac'].astype(int)
df['stupac'] = df['stupac'].astype(float)
df['stupac'] = df['stupac'].astype(str)

# Više stupaca odjednom
df = df.astype({'A': int, 'B': float, 'C': str})

# Datum/vrijeme
df['datum'] = pd.to_datetime(df['datum'])
df['datum'] = pd.to_datetime(df['datum'], format='%Y-%m-%d')
```

### Rad s datumima

```python
# Kreiranje
df['datum'] = pd.to_datetime('2024-01-15')

# Ekstrakcija komponenti
df['godina'] = df['datum'].dt.year
df['mjesec'] = df['datum'].dt.month
df['dan'] = df['datum'].dt.day
df['dan_u_tjednu'] = df['datum'].dt.dayofweek  # 0=ponedjeljak

# Razlike
df['dana_razlike'] = (df['datum2'] - df['datum1']).dt.days
```

### Reset index

```python
df.reset_index(drop=True, inplace=True)  # Reset index, odbaci stari
df.reset_index(inplace=True)              # Zadrži stari kao stupac
```

### Kopiranje

```python
df_kopija = df.copy()  # Duboka kopija (preporučeno)
df_view = df           # Samo referenca (opasno!)
```

---

## ⚡ Performanse

### Optimizacija memorije

```python
# Provjeri memorijsku potrošnju
df.memory_usage(deep=True)

# Optimiziraj numeričke tipove
df['int_stupac'] = pd.to_numeric(df['int_stupac'], downcast='integer')
df['float_stupac'] = pd.to_numeric(df['float_stupac'], downcast='float')

# Category tip za ponavljajuće vrijednosti
df['grad'] = df['grad'].astype('category')
```

### Chunks (za velike datoteke)

```python
# Čitaj u dijelovima
chunks = []
for chunk in pd.read_csv('velika_datoteka.csv', chunksize=10000):
    # Obradi chunk
    chunks.append(chunk)

df = pd.concat(chunks, ignore_index=True)
```

---

## 🚨 Česte greške i rješenja

### 1. SettingWithCopyWarning

```python
# ❌ Loše
df_filtrirano = df[df['A'] > 10]
df_filtrirano['B'] = 0  # Warning!

# ✅ Dobro
df_filtrirano = df[df['A'] > 10].copy()
df_filtrirano['B'] = 0

# ✅ Ili koristi loc
df.loc[df['A'] > 10, 'B'] = 0
```

### 2. Encoding problemi

```python
# ✅ Uvijek koristi utf-8
df = pd.read_csv('datoteka.csv', encoding='utf-8')
df.to_csv('datoteka.csv', encoding='utf-8')
```

### 3. Index problemi nakon filtriranja

```python
# Resetiraj index nakon filtriranja
df = df[df['A'] > 10].reset_index(drop=True)
```

---

## 📖 Dodatni resursi

- [Pandas dokumentacija](https://pandas.pydata.org/docs/)
- [Pandas Cheat Sheet](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf)
- [Real Python - Pandas tutorials](https://realpython.com/learning-paths/pandas-data-science/)

---

**Sretno s ETL projektima! 🚀**