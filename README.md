# Titanic GUI

Desktop aplikacija izrađena u Pythonu za rad s Titanic datasetom.

Aplikacija:
- učitava podatke iz `titanic.csv` u SQLite bazu
- prikazuje podatke u Tkinter GUI sučelju
- omogućuje filtriranje, pretraživanje i sortiranje podataka
- omogućuje export trenutno prikazanih podataka u novi CSV file

## Funkcionalnosti

- **Prikaz podataka** iz SQLite baze
- **Filteri**:
  - Survived
  - Pclass
  - Sex
  - Age range
- **Pretraga po imenu**
- **Sortiranje** po stupcima
- **Statistika rezultata** (broj prikazanih / ukupan broj zapisa)
- **Export filtriranih podataka** u CSV

## Tehnologije

- Python
- Tkinter
- SQLite
- SQLAlchemy

## Struktura projekta
```
.
├── database/
│   ├── base.py
│   ├── enums.py
│   └── model.py
├── exports/
├── gui.py
├── main.py
├── paths.py
├── services.py
├── titanic.csv
├── titanic.db
├── requirements.txt
└── README.md
```
## Instalacija
### 1. Kloniraj repozitorij
```
git clone <URL_REPOZITORIJA>
cd <IME_REPOZITORIJA>
```
### 2. Kreiraj virtualno okruženje
```
python -m venv <naziv po želji>
<naziv>\Scripts\activate
```
### 3. Instaliraj potrebne module
```
python -m pip install -r requirements.txt
```
## Pokretanje aplikacije

Pokreni:
```
python main.py
```
Prilikom prvog pokretanja aplikacija će:
1. provjeriti postoji li SQLite baza (`titanic.db`)
2. ako baza ne postoji, kreirati je
3. ako je baza prazna, učitati podatke iz `titanic.csv`

Nakon toga otvorit će se GUI aplikacija.

## Napomena o `titanic.csv`

File `titanic.csv` treba biti u glavnoj mapi projekta.

Aplikacija koristi taj file samo za **početno punjenje baze** ako je baza prazna.

Nakon što je baza jednom napunjena, aplikacija više ne ovisi o CSV fileu.

## Korištenje aplikacije
**Prikaz podataka**

Klikni na gumb:
```
Prikaži podatke
```
**Filtriranje**

Možeš filtrirati podatke po:
- statusu preživljavanja
- klasi
- spolu
- rasponu godina

**Pretraga**

U polje **Name search** možeš upisati dio imena putnika.

**Sortiranje**

Odaberi:
- kolonu po kojoj želiš sortirati
- smjer sortiranja (Asc / Dsc)

**Export**

Klikom na:
```
Export to CSV
```
izvozi se trenutno prikazan sadržaj tablice u novi CSV file.

Export fileovi spremaju se u mapu `exports/` koja se automatski kreira pri prvom exportu.

**Moguća poboljšanja**
- dodatni filteri (npr. Fare)
- klik na header za sortiranje
- dodatni GUI polish

---

Projekt je izrađen kao dio vježbe i učenja rada s:
- SQLite bazom
- SQLAlchemy ORM-om
- Tkinter GUI-em
- radom s CSV podacima