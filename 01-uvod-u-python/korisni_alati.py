
# Konstanta
PI = 3.141592653589793

# Funkcija za pozdrav
def pozdrav(ime):
    return f"Pozdrav, {ime}!"

# Funkcija za izračun BMI
def izračunaj_bmi(tezina, visina):
    """
    Težina u kg, visina u metrima
    """
    if visina <= 0:
        raise ValueError("Visina mora biti veća od 0")
    return tezina / (visina ** 2)

# Funkcija za provjeru parnosti broja
def je_paran(broj):
    return broj % 2 == 0
