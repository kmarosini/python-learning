# 🚀 Završni Projekt - Brza Referenca

## Pokretanje projekta u 5 koraka

### Korak 1: Priprema
```python
# Instaliraj potrebne pakete
pip install pandas numpy openpyxl requests beautifulsoup4

# Kopiraj cijeli notebook: 12_Zavrsni_Projekt_E-Commerce_Analitika.ipynb
```

### Korak 2: Generiraj test podatke
```python
# Pokreni ove funkcije:
df_prodaja = generiraj_prodaju(500)
proizvodi = generiraj_proizvode()
df_kupci = generiraj_kupce()
```

### Korak 3: Pokreni Extract
```python
extractor = ECommerceDataExtractor()
extractor.extract_all()
```

### Korak 4: Pokreni Transform & Analyze
```python
transformer = ECommerceTransformer(extractor)
transformer.transform_all()

analyzer = ECommerceAnalyzer(transformer)
analyzer.analyze_all()
```

### Korak 5: Pokreni Load
```python
loader = ECommerceLoader(transformer, analyzer)
loader.load_all()
```

## ILI - Sve odjednom!
```python
pipeline = CompleteETLPipeline("E-Commerce Analytics")
success = pipeline.run()
```

---

## 📁 Struktura projekta nakon izvršavanja

```
projekt/
│
├── data/
│   ├── raw/                    # Sirovi podaci
│   │   ├── prodaja.csv
│   │   ├── proizvodi.json
│   │   └── kupci.xlsx
│   │
│   ├── processed/              # Obrađeni podaci
│   │   ├── master_dataset.csv
│   │   └── ecommerce.db       # SQLite baza
│   │
│   └── reports/                # Izvještaji
│       ├── poslovni_izvjestaj.xlsx
│       ├── dashboard_data.json
│       ├── izvjestaj.html     # (bonus)
│       └── visualizations.png # (bonus)
│
└── logs/                       # Log datoteke
    └── etl_log_20250117_143022.txt
```

---

## 🎯 Ključne klase i njihove metode

### ECommerceDataExtractor
```python
.extract_all()          # Učitaj sve izvore
.extract_prodaja()      # Učitaj CSV
.extract_proizvode()    # Učitaj JSON
.extract_kupce()        # Učitaj Excel
```

### ECommerceTransformer
```python
.transform_all()         # Izvedi sve transformacije
.clean_data()            # Čišćenje
.enrich_data()           # Obogaćivanje
.create_master_dataset() # Spajanje
.calculate_metrics()     # Metrike
```

### ECommerceAnalyzer
```python
.analyze_all()           # Sve analize
.analiza_po_proizvodu()  # Top proizvodi
.analiza_po_gradu()      # Gradovi
.analiza_po_mjesecu()    # Trendovi
.analiza_kupaca()        # RFM analiza
.top_insights()          # Insighti
```

### ECommerceLoader
```python
.load_all()              # Spremi sve
.load_master_csv()       # CSV
.load_reports_excel()    # Excel
.load_database()         # SQLite
.load_summary_json()     # JSON
```

### CompleteETLPipeline
```python
.run()  # Pokreni kompletan pipeline
```

---

## 📊 Izvještaji koji se generiraju

### 1. Master Dataset (CSV)
- Sve transakcije s kompletnim informacijama
- Kolone: Datum, Proizvod, Kupac, Grad, Cijena, Profit, itd.

### 2. Excel Izvještaj (5 listova)
- **Master_Data**: Sample master dataseta
- **Analiza_Proizvoda**: Top proizvodi, prihod, profit
- **Analiza_Gradova**: Prodaja po lokacijama
- **Trend_Po_Mjesecima**: Mjesečni trend
- **RFM_Analiza_Kupaca**: Segmentacija kupaca

### 3. SQLite Baza (5 tablica)
- `transakcije`: Master dataset
- `analiza_proizvoda`: Agregacija proizvoda
- `analiza_gradova`: Agregacija gradova
- `trend_mjeseci`: Mjesečni podaci
- `rfm_kupci`: RFM segmentacija

### 4. JSON Dashboard Data
- Ključne metrike
- Top proizvodi (5)
- Top gradovi (3)
- Top kupci (5)

---

## 💡 Najčešći problemi i rješenja

### Problem: ModuleNotFoundError
```bash
# Rješenje:
pip install pandas openpyxl numpy
```

### Problem: FileNotFoundError
```python
# Rješenje: Provjeri strukture foldera
import os
os.makedirs('data/raw', exist_ok=True)
os.makedirs('data/processed', exist_ok=True)
os.makedirs('data/reports', exist_ok=True)
os.makedirs('logs', exist_ok=True)
```

### Problem: Encoding errors
```python
# Rješenje: Koristi encoding='utf-8'
df.to_csv('file.csv', encoding='utf-8')
pd.read_csv('file.csv', encoding='utf-8')
```

### Problem: SQLite locked
```python
# Rješenje: Zatvori sve konekcije
conn.close()
# ili koristi context manager:
with sqlite3.connect('db.db') as conn:
    # operacije
```

---

## 🔍 Kako provjeriti rezultate

### Provjeri CSV
```python
import pandas as pd
df = pd.read_csv('data/processed/master_dataset.csv')
print(df.shape)
print(df.head())
```

### Provjeri Excel
```python
xl = pd.ExcelFile('data/reports/poslovni_izvjestaj.xlsx')
print(xl.sheet_names)
df = pd.read_excel(xl, 'Analiza_Proizvoda')
print(df)
```

### Provjeri SQLite
```python
import sqlite3
conn = sqlite3.connect('data/processed/ecommerce.db')
df = pd.read_sql('SELECT * FROM analiza_proizvoda LIMIT 5', conn)
print(df)
conn.close()
```

### Provjeri JSON
```python
import json
with open('data/reports/dashboard_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
print(json.dumps(data, indent=2, ensure_ascii=False))
```

---

## 📈 Očekivani rezultati

Nakon pokretanja pipeline-a, trebao bi vidjeti:

```
📊 KLJUČNE MERIKE
- Ukupni prihod: ~1,500,000 - 2,500,000 kn
- Ukupni profit: ~500,000 - 1,000,000 kn
- Broj transakcija: ~400-450 (od 500, ~10% otkazano)
- Broj kupaca: 30-40 (koji su kupili)

📦 TOP PROIZVODI
1. Laptopi (najveći prihod)
2. Mobiteli
3. Audio oprema

🏙️ TOP GRADOVI
1. Zagreb (najviše kupaca)
2. Split
3. Rijeka

👥 SEGMENTI KUPACA
- VIP: 5-10%
- Standard: 70-80%
- Neaktivni: 10-20%
```

---

## 🎯 Checklis za evaluaciju

Provjeri jeste li uspješno:

### Extract ✅
- [ ] Učitan CSV (prodaja.csv)
- [ ] Učitan JSON (proizvodi.json)
- [ ] Učitan Excel (kupci.xlsx)
- [ ] Nema grešaka pri učitavanju

### Transform ✅
- [ ] Uklonjene otkazane transakcije
- [ ] Dodane nove kolone (Godina, Mjesec, itd.)
- [ ] Master dataset spojen (prodaja + proizvodi + kupci)
- [ ] Izračunat profit i profit marža
- [ ] Ključne metrike izračunate

### Analyze ✅
- [ ] Analiza po proizvodu generirana
- [ ] Analiza po gradu generirana
- [ ] Trend po mjesecima generiran
- [ ] RFM analiza kupaca generirana
- [ ] Top insighti prikazani

### Load ✅
- [ ] CSV spremljen
- [ ] Excel spremljen (5 listova)
- [ ] SQLite baza kreirana (5 tablica)
- [ ] JSON spremljen
- [ ] Log datoteka kreirana

---

## 🚀 Proširenja projekta (Ideje)

### Kratkoročno (1-2 dana)
1. Dodaj vizualizacije (matplotlib/seaborn)
2. Generiraj HTML izvještaj
3. Dodaj više metrika (LTV, Churn Rate)

### Srednje rok (1 tjedan)
1. Streamlit dashboard
2. Automatsko slanje email izvještaja
3. Integracija s Google Sheets
4. Export u PDF

### Dugoročno (1+ mjesec)
1. Machine Learning predikcije
2. Real-time analytics
3. Cloud deployment (AWS/Azure)
4. Rest API za pristup podacima
5. Web aplikacija (Flask/Django)

---

## 📚 Dodatni resursi

### Dokumentacija
- [Pandas](https://pandas.pydata.org/docs/)
- [SQLite](https://www.sqlite.org/docs.html)
- [OpenPyXL](https://openpyxl.readthedocs.io/)

### Tutorials
- [Real Python - ETL](https://realpython.com/)
- [Towards Data Science](https://towardsdatascience.com/)
- [Kaggle Learn](https://www.kaggle.com/learn)

### Tools
- [DB Browser for SQLite](https://sqlitebrowser.org/) - GUI za SQLite
- [Jupyter Notebook](https://jupyter.org/) - Interactive coding
- [VS Code](https://code.visualstudio.com/) - IDE

---

## 🎓 Vještine koje si stekao

### Tehničke
✅ Python OOP (klase, metode, inheritance)  
✅ Pandas (učitavanje, transformacija, analiza)  
✅ SQL basics (SQLite, CREATE, INSERT, SELECT)  
✅ ETL pipeline development  
✅ Data cleaning & transformation  
✅ Error handling & logging  

### Poslovne
✅ E-commerce metriky (RFM, profit, AOV)  
✅ Business intelligence reporting  
✅ Customer segmentation  
✅ Trend analysis  
✅ KPI tracking  

### Soft skills
✅ Problem solving  
✅ Strukturiranje projekta  
✅ Dokumentacija  
✅ Best practices  
✅ Production-ready code  

---

## 💼 Kako predstaviti projekt na intervjuu

### Lift pitch (30 sekundi)
"Razvio sam automatski ETL sustav za e-commerce analitiku koji dohvaća podatke iz različitih izvora (CSV, JSON, Excel), čisti i transformira ih, spaja u master dataset, izvodi napredne analize poput RFM segmentacije kupaca, i generira izvještaje u više formata uključujući Excel, SQLite bazu i JSON za web dashboard."

### Technical deep dive (5 minuta)
1. **Arhitektura**: 4 glavne klase (Extract, Transform, Analyze, Load)
2. **Extract**: Dohvaćanje iz 3 različita izvora
3. **Transform**: Čišćenje, spajanje, obogaćivanje podataka
4. **Analyze**: RFM analiza, trendovi, segmentacija
5. **Load**: Export u 4 formata za različite potrebe
6. **Automation**: Kompletan pipeline s loggingom i error handlingom

### Rezultati
- Obrađuje 500+ transakcija
- Analizira 50+ kupaca
- Generira 4 različita izvještaja
- Izvršava se za <10 sekundi
- Production-ready kod s error handlingom

---

## ✉️ Kontakt i podrška

Imaš pitanja o projektu?
- Provjeri dokumentaciju u notebooku
- Pregledaj error log datoteke
- Debuggiraj korak po korak

**Sretno s projektom! 🚀**

---
**Autor:** Nikola Roginić
**Verzija:** 1.0  
**Zadnje ažurirano:** 2025  
