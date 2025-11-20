# ETL Proces - Kompletni Sadržaj 🔄

## 📚 Sadržaj ETL modula

1. [Extract - Dohvat Podataka](#09-extract-dohvat-podataka)
2. [Transform - Obrada Podataka](#10-transform-obrada-podataka)
3. [Load - Spremanje Podataka](#11-load-spremanje-podataka)

---

## 09 Extract - Dohvat Podataka

### Što je ETL?
**ETL** = Extract → Transform → Load
- Process obrade podataka u 3 koraka
- Koristi se za analizu, migraciju, Business Intelligence
- Priprema podataka za Machine Learning

### Izvori podataka

#### CSV datoteke
```python
import pandas as pd

# Osnovno učitavanje
df = pd.read_csv('podaci.csv', encoding='utf-8')

# Napredne opcije
df = pd.read_csv(
    'podaci.csv',
    sep=';',
    decimal=',',
    usecols=['Kolona1', 'Kolona2'],
    nrows=1000
)
```

#### Excel datoteke
```python
# Jedan list
df = pd.read_excel('podaci.xlsx', sheet_name='Sheet1')

# Svi listovi
excel_file = pd.ExcelFile('izvjestaj.xlsx')
for sheet in excel_file.sheet_names:
    df = pd.read_excel(excel_file, sheet_name=sheet)
```

#### JSON datoteke
```python
# Jednostavni JSON
df = pd.read_json('podaci.json')

# Nested JSON (ugnježdeni)
df = pd.json_normalize(data['nested_field'])
```

#### Web API-ji
```python
import requests

response = requests.get('https://api.example.com/data')
data = response.json()
df = pd.DataFrame(data)
```

#### Web Scraping
```python
from bs4 import BeautifulSoup
import requests

response = requests.get('https://example.com')
soup = BeautifulSoup(response.content, 'html.parser')

# Parsiranje podataka
elements = soup.find_all('div', class_='data')
```

### Ključne funkcije
- `pd.read_csv()` - CSV datoteke
- `pd.read_excel()` - Excel datoteke
- `pd.read_json()` - JSON datoteke
- `requests.get()` - HTTP zahtjevi
- `BeautifulSoup()` - HTML parsiranje

---

## 10 Transform - Obrada Podataka

### Čišćenje podataka

#### Nedostajući podaci
```python
# Detekcija
df.isnull().sum()
df.isnull().sum() / len(df) * 100  # Postotak

# Uklanjanje
df.dropna()              # Ukloni redke s null
df.dropna(axis=1)        # Ukloni kolone s null

# Popunjavanje
df.fillna(0)             # Specifična vrijednost
df.fillna(df.mean())     # Prosjek
df.fillna(df.median())   # Medijan
df.fillna(df.mode()[0])  # Mod
```

#### Duplikati
```python
# Provjera
df.duplicated().sum()

# Uklanjanje
df.drop_duplicates()
df.drop_duplicates(subset=['Kolona'], keep='first')
```

#### Čišćenje stringova
```python
df['Kolona'] = df['Kolona'].str.strip()    # Razmaci
df['Kolona'] = df['Kolona'].str.lower()    # Lowercase
df['Kolona'] = df['Kolona'].str.title()    # Title Case
df['Kolona'] = df['Kolona'].str.replace('-', '')  # Zamjena
```

### Filtriranje
```python
# Jedan uvjet
df[df['Godine'] > 25]

# Više uvjeta (AND)
df[(df['Grad'] == 'Zagreb') & (df['Plaća'] > 5000)]

# Više uvjeta (OR)
df[(df['Grad'] == 'Zagreb') | (df['Grad'] == 'Split')]

# isin() za više vrijednosti
df[df['Grad'].isin(['Zagreb', 'Split', 'Rijeka'])]
```

### Transformacije

#### Nove kolone
```python
# Aritmetičke operacije
df['Novo'] = df['A'] + df['B']

# Uvjetno kreiranje
import numpy as np
df['Kategorija'] = np.where(df['Cijena'] > 1000, 'Skupo', 'Jeftino')

# Višestruki uvjeti
uvjeti = [df['X'] < 10, df['X'] < 20]
izbori = ['Malo', 'Srednje']
df['Kategorija'] = np.select(uvjeti, izbori, default='Puno')
```

#### Promjena tipova
```python
df['Kolona'] = df['Kolona'].astype(int)
df['Kolona'] = df['Kolona'].astype(float)
df['Datum'] = pd.to_datetime(df['Datum'])
```

#### Rad s datumima
```python
df['Godina'] = df['Datum'].dt.year
df['Mjesec'] = df['Datum'].dt.month
df['Dan'] = df['Datum'].dt.day
df['Dan_u_tjednu'] = df['Datum'].dt.day_name()
```

### Agregacija i grupiranje
```python
# Grupiranje
df.groupby('Grad')['Plaća'].mean()

# Više agregacija
df.groupby('Grad').agg({
    'Plaća': ['sum', 'mean', 'count'],
    'Godine': 'mean'
})

# Grupiranje po više kolona
df.groupby(['Grad', 'Odjel']).agg({
    'Plaća': 'sum'
}).reset_index()
```

### Spajanje dataseta
```python
# Inner join
pd.merge(df1, df2, on='ID', how='inner')

# Left join
pd.merge(df1, df2, on='ID', how='left')

# Outer join
pd.merge(df1, df2, on='ID', how='outer')

# Spajanje po različitim imenima
pd.merge(df1, df2, left_on='ID1', right_on='ID2')
```

### Ključne funkcije
- `df.dropna()` - Uklanjanje null
- `df.fillna()` - Popunjavanje null
- `df.drop_duplicates()` - Uklanjanje duplikata
- `df.groupby()` - Grupiranje
- `pd.merge()` - Spajanje

---

## 11 Load - Spremanje Podataka

### CSV format
```python
# Osnovno spremanje
df.to_csv('podaci.csv', index=False, encoding='utf-8')

# Napredne opcije
df.to_csv(
    'podaci.csv',
    index=False,
    encoding='utf-8',
    sep=';',
    decimal=',',
    columns=['Ime', 'Grad']
)

# Append mode
df.to_csv('podaci.csv', mode='a', header=False, index=False)
```

### Excel format
```python
# Jedan list
df.to_excel('podaci.xlsx', sheet_name='Podaci', index=False)

# Više listova
with pd.ExcelWriter('izvjestaj.xlsx') as writer:
    df1.to_excel(writer, sheet_name='List1', index=False)
    df2.to_excel(writer, sheet_name='List2', index=False)
```

### JSON format
```python
# Records orijentacija (lista objekata)
df.to_json('podaci.json', orient='records', indent=4, force_ascii=False)

# Index orijentacija
df.to_json('podaci.json', orient='index', indent=4)

# Columns orijentacija
df.to_json('podaci.json', orient='columns', indent=4)
```

### SQLite baza podataka
```python
import sqlite3

# Kreiranje/povezivanje
conn = sqlite3.connect('baza.db')

# Spremanje
df.to_sql('tablica', conn, if_exists='replace', index=False)

# if_exists opcije:
# - 'fail' - greška ako postoji (default)
# - 'replace' - zamijeni tablicu
# - 'append' - dodaj redke

# Čitanje natrag
df = pd.read_sql('SELECT * FROM tablica', conn)

conn.close()
```

### SQL operacije
```python
import sqlite3

conn = sqlite3.connect('baza.db')
cursor = conn.cursor()

# Kreiranje tablice
cursor.execute('''
    CREATE TABLE IF NOT EXISTS korisnici (
        id INTEGER PRIMARY KEY,
        ime TEXT NOT NULL,
        email TEXT UNIQUE
    )
''')

# Insert
cursor.execute(
    'INSERT INTO korisnici (ime, email) VALUES (?, ?)',
    ('Ana', 'ana@mail.com')
)

conn.commit()
conn.close()
```

### Ključne funkcije
- `df.to_csv()` - Spremanje u CSV
- `df.to_excel()` - Spremanje u Excel
- `df.to_json()` - Spremanje u JSON
- `df.to_sql()` - Spremanje u SQL bazu

---

## 🔄 Kompletni ETL Pipeline

### Primjer klase
```python
class ETLPipeline:
    def __init__(self, naziv):
        self.naziv = naziv
        self.podaci = None
        self.log = []
    
    # EXTRACT
    def extract_csv(self, datoteka):
        self.podaci = pd.read_csv(datoteka)
        self.log.append(f"Extract: {len(self.podaci)} redaka")
        return self
    
    # TRANSFORM
    def transform_clean(self):
        self.podaci = self.podaci.dropna()
        self.log.append("Transform: Očišćeno")
        return self
    
    def transform_filter(self, uvjet):
        self.podaci = self.podaci[uvjet(self.podaci)]
        self.log.append("Transform: Filtrirano")
        return self
    
    # LOAD
    def load_csv(self, datoteka):
        self.podaci.to_csv(datoteka, index=False)
        self.log.append(f"Load: Spremljeno u {datoteka}")
        return self
    
    def izvjestaj(self):
        for stavka in self.log:
            print(stavka)

# Korištenje
pipeline = ETLPipeline("Prodaja")
pipeline \
    .extract_csv('sirovi.csv') \
    .transform_clean() \
    .transform_filter(lambda df: df['Cijena'] > 100) \
    .load_csv('obrađeni.csv') \
    .izvjestaj()
```

---

## 💡 Best Practices

### 1. Extract faza
- ✅ Uvijek koristi encoding='utf-8'
- ✅ Provjeri postoje li datoteke prije učitavanja
- ✅ Koristi try-except blokove za error handling
- ✅ Logiraj što učitavaš i odakle

### 2. Transform faza
- ✅ Dokumentiraj svaku transformaciju
- ✅ Zadrži originalne podatke prije transformacije
- ✅ Validiraj podatke nakon svake transformacije
- ✅ Koristi method chaining za čitljivost

### 3. Load faza
- ✅ Provjeri prije prepisivanja postojećih datoteka
- ✅ Koristi backup prije spremanja u bazu
- ✅ Testiraj može li se učitati natrag ono što si spremio
- ✅ Kreiraj metadata (vrijeme, verzija, izvor)

### 4. Općenito
- ✅ Koristi version control (Git)
- ✅ Kreiraj log datoteke
- ✅ Automatski izvještaji o uspjehu/greškama
- ✅ Testiraj na malim podacima prvo

---

## 📊 Tipični ETL workflow

```
┌─────────────┐
│   EXTRACT   │ → Dohvati iz izvora (CSV, API, DB)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  VALIDATE   │ → Provjeri format, tipove, null
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ TRANSFORM   │ → Čisti, filtriraj, agreg iraj
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  VALIDATE   │ → Provjeri rezultate transformacije
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    LOAD     │ → Spremi u odredište
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   VERIFY    │ → Provjeri spremljeno
└─────────────┘
```

---

## 🎯 Najčešći problemi i rješenja

### Problem: Encoding greške
```python
# Rješenje
df = pd.read_csv('file.csv', encoding='utf-8')
# ili
df = pd.read_csv('file.csv', encoding='latin-1')
```

### Problem: Memory error na velikim datotekama
```python
# Rješenje: Čitaj u chunkovima
chunks = pd.read_csv('large.csv', chunksize=10000)
for chunk in chunks:
    process(chunk)
```

### Problem: Različiti separatori u CSV
```python
# Rješenje
df = pd.read_csv('file.csv', sep=';')  # ili '\t', '|', itd.
```

### Problem: Datumi nisu prepoznati
```python
# Rješenje
df['Datum'] = pd.to_datetime(df['Datum'], format='%d.%m.%Y')
```

### Problem: Duplikati u bazi
```python
# Rješenje: Koristi UNIQUE constraint ili provjeri prije inserta
df.to_sql('table', conn, if_exists='append', index=False)
```

---

## 🛠️ Korisne biblioteke za ETL

### Obavezne
- **pandas** - Manipulacija podataka
- **numpy** - Numeričke operacije
- **sqlite3** - SQLite baza (ugrađeno u Python)

### Preporučene
- **requests** - HTTP zahtjevi
- **beautifulsoup4** - Web scraping
- **openpyxl** - Excel datoteke
- **sqlalchemy** - Napredni SQL ORM

### Za napredne projekte
- **apache-airflow** - Orkestra cija ETL
- **dask** - Paralelna obrada velikih podataka
- **prefect** - Moderni workflow management
- **great_expectations** - Data validation

---

## 📈 Primjeri stvarnih ETL projekata

### 1. E-commerce analitika
```
Extract:
- Prodaja iz MySQL baze
- Web analitika iz Google Analytics API
- Inventar iz Excel datoteka

Transform:
- Spoji sve izvore po proizvodu
- Izračunaj ROI, conversion rate
- Agregacija po danima/mjesecima

Load:
- Data warehouse (PostgreSQL)
- Dashboard izvještaji (CSV)
- JSON za frontend
```

### 2. Marketing kampanje
```
Extract:
- Email metrике iz Mailchimp API
- Social media iz Facebook/Instagram API
- Ad spend iz Google Ads

Transform:
- Normalizacija formata
- Izračun engagement rate
- Attribution modeling

Load:
- Marketing dashboard (Excel)
- Executive izvještaj (PDF)
- Real-time metrics (API)
```

### 3. IoT senzori
```
Extract:
- Streaming data iz senzora (MQTT)
- Weather API
- Konfig uracija iz JSON

Transform:
- Time-series resampling
- Anomaly detection
- Rolling averages

Load:
- Time-series database (InfluxDB)
- Alerting system
- Visualization tool
```

---

## 🎓 Što si naučio u ETL modulu?

### Extract (Dohvat)
✅ Učitavanje CSV, Excel, JSON datoteka  
✅ Dohvaćanje podataka s API-ja  
✅ Web scraping s BeautifulSoup  
✅ Error handling i validacija  

### Transform (Obrada)
✅ Čišćenje podataka (null, duplikati)  
✅ Filtriranje i selekcija podataka  
✅ Kreiranje novih kolona  
✅ Agregacija i grupiranje  
✅ Spajanje dataseta (merge/join)  
✅ Rad s datumima i vremenom  

### Load (Spremanje)
✅ Spremanje u CSV format  
✅ Kreiranje Excel datoteka (multi-sheet)  
✅ Export u JSON  
✅ Rad sa SQLite bazama  
✅ SQL operacije (CREATE, INSERT, SELECT)  

### Pipeline Development
✅ Kreiranje ETL klasa  
✅ Method chaining  
✅ Logging i izvještavanje  
✅ Error handling  
✅ Best practices  

---

## 🚀 Sljedeći koraci

### Za daljnje usavršavanje:
1. **Proučи napredne Pandas operacije** (pivot, melt, stack)
2. **Nauči SQL dublje** (JOIN, subqueries, window functions)
3. **Istraži Apache Airflow** za orkest raciju ETL
4. **Nauči o Data Warehousing** konceptima
5. **Upoznaj Cloud ETL** servise (AWS Glue, Azure Data Factory)

### Projekti za vježbu:
- 📊 Dashboard za praćenje osobnih financija
- 🛒 Analiza e-commerce podataka
- 📱 Social media analytics agregator
- 🌦️ Weather data collector i analyzer
- 💰 Crypto currency tracker

---

**Autor:** Nikola Roginić 
**Verzija:** 1.0  
**Datum:** 2025

---

## 📝 Bilješke

```
Moji ETL projekti:
- 
- 
- 

Resursi koje želim istražiti:
- 
- 

Pitanja:
- 
- 
```