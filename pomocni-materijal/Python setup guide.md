# Python Setup Guide

## 🔧 1. Instalacija Pythona

### 💼 Ako koristite **poslovni laptop (Windows)**
Preporučena opcija: **Microsoft Store instalacija**.

1. Otvorite **Microsoft Store**.
2. U tražilicu upišite: `Python 3.x` (najnovija verzija).
3. Odaberite verziju od **Python Software Foundation**.
4. Kliknite **Get** / **Install**.

**Prednosti:**
- Nisu potrebna administratorska prava.
- PATH se automatski configurira
- Stabilna i sigurna instalacija

---

### 🏠 Ako koristite **privatni laptop (Windows/Mac/Linux)**
1. Posjetite: https://www.python.org/downloads/
2. Preuzmite instalaciju za svoj OS.
3. Kod instalacije na Windowsu uključite:
   - ✔ **Add Python to PATH**
   - ✔ **Install pip**

---

## 🖥 2. Instalacija Visual Studio Code (VS Code)
1. Preuzmite sa službene stranice: https://code.visualstudio.com/
2. Instalirajte prema uputama

### 📦 Preporučene ekstenzije
Nakon instalacije, u VS Code otvorite **Extensions** (`Ctrl + Shift + X`) i instalirajte:

- **Python** (Microsoft)
- **Jupyter** (Microsoft)
- **Prettier – Code Formatter**
- **Error Lens** (preporučeno za jasnije vidljive greške)
- **GitLens** (za rad s Git repozitorijima)
- **Python Extension Pack** (opcionalno)

---

## 🧪 3. Provjera instalacije
U terminal (CMD, PowerShell ili VS Code Terminal) upišite:

```bash
python --version
pip --version
```

Ako se pojavi verzija, Python i pip su instalirani

Za provjeru Jupyter Notebooks:

```bash
pip install notebook
jupyter notebook
```

Ako se otvori preglednik sve radi

---

## 🔄 4. Dodatni alati (opcionalno)

### ✔ Git
Za verzioniranje i osnovni rad s repozitorijima.
Preuzmite: https://git-scm.com/

