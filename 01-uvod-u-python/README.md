# Python Osnove - Kompletni Sadržaj 🐍

## 📚 Sadržaj tečaja

1. [Uvod u Python](#01-uvod-u-python)
2. [Varijable i Operatori](#02-varijable-i-operatori)
3. [Rad sa Stringovima](#03-rad-sa-stringovima)
4. [Kontrolne Strukture](#04-kontrolne-strukture)
5. [Funkcije](#05-funkcije)
6. [Kolekcije](#06-kolekcije)
7. [Moduli](#07-moduli)
8. [Rad sa Datotekama](#08-rad-sa-datotekama)

---

## 01 Uvod u Python

### Ključni koncepti
- Python je jednostavan, moćan i popularan programski jezik
- Koristi se za web development, analizu podataka, AI, automatizaciju
- `print()` funkcija ispisuje tekst na ekran

### Tipovi podataka
```python
# Integer (cijeli brojevi)
broj = 25

# Float (decimalni brojevi)
cijena = 99.99

# String (tekst)
ime = "Ana"

# Boolean (logičke vrijednosti)
je_sunčano = True
```

### Što si naučio
- ✅ Kako ispisati tekst s `print()`
- ✅ Osnovni tipovi podataka (int, float, str, bool)
- ✅ Kako Python automatski prepoznaje tipove
- ✅ Kako provjeriti tip s `type()`

---

## 02 Varijable i Operatori

### Imenovanje varijabli
- Koristi mala slova i donju crtu: `broj_studenata`
- Ne može početi s brojem
- Budi deskriptivan

### Aritmetički operatori
```python
a = 10
b = 3

a + b    # Zbrajanje: 13
a - b    # Oduzimanje: 7
a * b    # Množenje: 30
a / b    # Dijeljenje: 3.333...
a // b   # Cjelobrojno dijeljenje: 3
a % b    # Ostatak (modulo): 1
a ** b   # Potenciranje: 1000
```

### Operatori usporedbe
```python
a == b   # Jednako
a != b   # Različito
a > b    # Veće
a < b    # Manje
a >= b   # Veće ili jednako
a <= b   # Manje ili jednako
```

### Logički operatori
```python
and  # Oba uvjeta moraju biti True
or   # Barem jedan uvjet mora biti True
not  # Obrće vrijednost
```

### F-stringovi
```python
ime = "Marko"
godine = 25
print(f"Moje ime je {ime} i imam {godine} godina.")
```

### Što si naučio
- ✅ Aritmetički operatori (+, -, *, /, //, %, **)
- ✅ Operatori usporedbe (==, !=, <, >, <=, >=)
- ✅ Logički operatori (and, or, not)
- ✅ F-stringovi za formatiranje

---

## 03 Rad sa Stringovima

### Osnovne operacije
```python
# Spajanje
puno_ime = "Marko" + " " + "Horvat"

# Ponavljanje
print("Ha" * 5)  # HaHaHaHaHa

# Duljina
print(len("Python"))  # 6
```

### Indeksiranje i slicing
```python
tekst = "PYTHON"
tekst[0]     # P (prvi znak)
tekst[-1]    # N (zadnji znak)
tekst[0:3]   # PYT
tekst[::-1]  # NOHTYP (obrnut string)
```

### Važne metode
```python
tekst = "Python je Super"

tekst.upper()         # PYTHON JE SUPER
tekst.lower()         # python je super
tekst.strip()         # Ukloni razmake
tekst.replace("a", "b")  # Zamijeni
tekst.split()         # Podijeli u listu
" ".join(lista)       # Spoji listu u string
"@" in tekst          # Provjera sadrži li
```

### Što si naučio
- ✅ Spajanje i ponavljanje stringova
- ✅ Indeksiranje i slicing [start:end:step]
- ✅ Važne metode: upper(), lower(), strip(), replace(), split(), join()
- ✅ Provjera sadržaja: in, startswith(), endswith()

---

## 04 Kontrolne Strukture

### If-Elif-Else
```python
if uvjet:
    # Izvršava se ako je uvjet True
elif drugi_uvjet:
    # Izvršava se ako je drugi uvjet True
else:
    # Izvršava se ako ništa nije True
```

### For petlja
```python
# Iteracija kroz range
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Iteracija kroz listu
voce = ["jabuka", "banana", "naranča"]
for voce_pojedinacno in voce:
    print(voce_pojedinacno)
```

### While petlja
```python
broj = 5
while broj > 0:
    print(broj)
    broj -= 1
```

### Break i Continue
```python
# Break - izlazak iz petlje
for i in range(10):
    if i == 5:
        break  # Prestani s petljom

# Continue - preskoči iteraciju
for i in range(10):
    if i % 2 == 0:
        continue  # Preskoči parne brojeve
    print(i)
```

### Što si naučio
- ✅ If/elif/else - donošenje odluka
- ✅ For petlje - iteracija kroz kolekcije
- ✅ While petlje - ponavljanje dok je uvjet True
- ✅ Break - izlazak iz petlje
- ✅ Continue - preskakanje iteracije

---

## 05 Funkcije

### Definiranje funkcije
```python
def ime_funkcije(parametri):
    """Docstring - opis funkcije"""
    # Kod funkcije
    return rezultat
```

### Parametri
```python
# Obični parametri
def pozdrav(ime):
    print(f"Zdravo, {ime}!")

# Zadane vrijednosti
def pozdrav(ime, poruka="Dobrodošli!"):
    print(f"{ime}, {poruka}")

# Više parametara
def predstavi(ime, prezime, godine):
    print(f"{ime} {prezime}, {godine} godina")
```

### Return vrijednosti
```python
def zbroj(a, b):
    return a + b

rezultat = zbroj(5, 3)  # 8

# Vraćanje više vrijednosti
def podijeli_i_ostatak(a, b):
    return a // b, a % b

kvocijent, ostatak = podijeli_i_ostatak(17, 5)
```

### Lambda funkcije
```python
# Kratke anonimne funkcije
kvadrat = lambda x: x ** 2
print(kvadrat(5))  # 25
```

### Što si naučio
- ✅ Definiranje funkcija s `def`
- ✅ Parametri (pozicionirani, imenovani, zadani)
- ✅ Return vrijednosti
- ✅ Docstring dokumentacija
- ✅ Lambda funkcije

---

## 06 Kolekcije

### Liste - promjenjive, sortirane
```python
# Kreiranje
brojevi = [1, 2, 3, 4, 5]
voce = ["jabuka", "banana", "naranča"]

# Pristup
print(brojevi[0])   # Prvi element
print(brojevi[-1])  # Zadnji element

# Metode
lista.append(element)      # Dodaj na kraj
lista.insert(index, elem)  # Dodaj na poziciju
lista.remove(element)      # Ukloni element
lista.pop(index)           # Ukloni i vrati
lista.sort()               # Sortiraj

# List comprehension
kvadrati = [x**2 for x in range(10)]
parni = [x for x in range(20) if x % 2 == 0]
```

### Tupleovi - nepromjenjive
```python
koordinate = (10, 20)
x, y = koordinate  # Raspakiranje
```

### Setovi - jedinstveni elementi
```python
brojevi = {1, 2, 3, 4, 5}
brojevi.add(6)
brojevi.remove(3)

# Operacije
a | b  # Unija
a & b  # Presjek
a - b  # Razlika
```

### Rječnici - ključ:vrijednost parovi
```python
osoba = {
    "ime": "Ana",
    "godine": 25,
    "grad": "Zagreb"
}

# Pristup
print(osoba["ime"])
print(osoba.get("email", "N/A"))

# Metode
osoba.keys()    # Svi ključevi
osoba.values()  # Sve vrijednosti
osoba.items()   # Parovi

# Iteracija
for ključ, vrijednost in osoba.items():
    print(f"{ključ}: {vrijednost}")
```

### Što si naučio
- ✅ Liste - promjenjive kolekcije
- ✅ Tupleovi - nepromjenjive kolekcije
- ✅ Setovi - bez duplikata
- ✅ Rječnici - parovi ključ-vrijednost
- ✅ List comprehension

---

## 07 Moduli

### Import modula
```python
# Cijeli modul
import math
print(math.sqrt(16))

# Specifične funkcije
from math import sqrt, pi
print(sqrt(25))

# S alijasom
import math as m
print(m.pi)
```

### Math modul
```python
import math

math.sqrt(x)      # Korijen
math.pow(x, y)    # Potenciranje
math.factorial(n) # Faktorijel
math.ceil(x)      # Zaokruži gore
math.floor(x)     # Zaokruži dolje
math.pi           # Pi konstanta
```

### Random modul
```python
import random

random.randint(1, 10)        # Slučajan broj
random.random()              # 0.0 - 1.0
random.choice(lista)         # Slučajan element
random.shuffle(lista)        # Pomiješaj listu
random.sample(lista, k)      # k slučajnih elemenata
```

### Datetime modul
```python
from datetime import datetime, date, timedelta

# Trenutno vrijeme
sada = datetime.now()

# Formatiranje
sada.strftime("%d.%m.%Y %H:%M:%S")

# Računanje s datumima
sutra = date.today() + timedelta(days=1)
prije_tjedan = date.today() - timedelta(weeks=1)
```

### Vlastiti moduli
```python
# korisni_alati.py
def pozdrav(ime):
    return f"Zdravo, {ime}!"

# glavni.py
import korisni_alati
print(korisni_alati.pozdrav("Ana"))
```

### Što si naučio
- ✅ Import modula (import, from...import)
- ✅ Math modul - matematičke operacije
- ✅ Random modul - slučajni brojevi
- ✅ Datetime modul - rad s datumima
- ✅ Kreiranje vlastitih modula

---

## 08 Rad sa Datotekama

### Čitanje datoteka
```python
# Context manager (preporučeno)
with open("datoteka.txt", "r", encoding="utf-8") as file:
    sadržaj = file.read()
    print(sadržaj)

# Čitanje redaka
with open("datoteka.txt", "r") as file:
    for redak in file:
        print(redak.strip())
```

### Pisanje u datoteke
```python
# Pisanje (prepisuje postojeći sadržaj)
with open("nova.txt", "w", encoding="utf-8") as file:
    file.write("Prvi redak\n")
    file.write("Drugi redak\n")

# Dodavanje (append)
with open("nova.txt", "a", encoding="utf-8") as file:
    file.write("Dodano na kraj\n")
```

### CSV datoteke
```python
import csv

# Čitanje CSV
with open("podaci.csv", "r", encoding="utf-8") as file:
    čitač = csv.reader(file)
    for redak in čitač:
        print(redak)

# Pisanje CSV
with open("izlaz.csv", "w", newline="", encoding="utf-8") as file:
    pisač = csv.writer(file)
    pisač.writerow(["Ime", "Godine"])
    pisač.writerow(["Ana", 25])
```

### JSON datoteke
```python
import json

# Čitanje JSON
with open("podaci.json", "r", encoding="utf-8") as file:
    podaci = json.load(file)

# Pisanje JSON
osoba = {"ime": "Ana", "godine": 25}
with open("osoba.json", "w", encoding="utf-8") as file:
    json.dump(osoba, file, indent=4, ensure_ascii=False)
```

### OS modul
```python
import os

os.path.exists("file.txt")   # Postoji li?
os.path.isfile("file.txt")   # Je li datoteka?
os.path.isdir("folder")      # Je li folder?
os.path.getsize("file.txt")  # Veličina
os.listdir(".")              # Lista datoteka
os.remove("file.txt")        # Obriši
os.rename("old.txt", "new.txt")  # Preimenuj
```

### Što si naučio
- ✅ Čitanje i pisanje datoteka
- ✅ Context manager (with)
- ✅ Rad s CSV datotekama
- ✅ Rad s JSON datotekama
- ✅ OS modul za manipulaciju datotekama

---

## 🎉 Završio si Python osnove!

### Sada znaš:
- ✅ Osnove Pythona (varijable, tipovi, operatori)
- ✅ Stringove i manipulaciju teksta
- ✅ Kontrolne strukture (if/else, petlje)
- ✅ Funkcije i njihovu primjenu
- ✅ Kolekcije (liste, tupleovi, setovi, rječnici)
- ✅ Module i biblioteke
- ✅ Rad s datotekama

### 🚀 Sljedeći korak: ETL Proces
Spreman si za sljedeću razinu - naučiti ćeš kako:
- **Extract** - Dohvaćati podatke iz različitih izvora
- **Transform** - Čistiti i transformirati podatke
- **Load** - Spremati obrađene podatke

---

## 📖 Resursi za daljnje učenje

### Službena dokumentacija
- [Python.org](https://www.python.org/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)

### Online platforme
- [Real Python](https://realpython.com/)
- [Python for Everybody](https://www.py4e.com/)
- [Automate the Boring Stuff](https://automatetheboringstuff.com/)

### Vježbanje
- [LeetCode](https://leetcode.com/)
- [HackerRank](https://www.hackerrank.com/domains/python)
- [Codewars](https://www.codewars.com/)

---

## 💡 Savjeti za daljnji napredak

1. **Vježbaj svakodnevno** - Makar 30 minuta dnevno
2. **Radi projekte** - Primijeni ono što učiš
3. **Čitaj tuđi kod** - Uči od drugih programera
4. **Postavljaj pitanja** - Zajednica je tu da pomogne
5. **Budi strpljiv** - Programiranje se uči s vremenom

---

**Autor:** Nikola Roginić  
**Verzija:** 1.0  
**Datum:** 2025

---

## 📝 Bilješke

Koristi ovaj prostor za vlastite bilješke tijekom učenja:

```
Što sam danas naučio:
- 
- 
- 

Pitanja za istraživanje:
- 
- 

Ideje za projekte:
- 
- 
```