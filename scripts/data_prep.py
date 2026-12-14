"""
data_prep.py
Lettura e pulizia di base del dataset UCI
"Predict Students' Dropout and Academic Success" (id 697, CC BY 4.0).
"""
from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/data.csv")

# --- Gruppi di variabili (servono per scegliere cosa usare, e come trattarlo) ---
TARGET = "Target"

BINARY = [  # 0/1
    "Daytime/evening attendance", "Displaced", "Educational special needs",
    "Debtor", "Tuition fees up to date", "Gender", "Scholarship holder",
    "International",
]
NOMINAL = [  # codici-etichetta: NON hanno senso in una distanza
    "Marital status", "Application mode", "Course", "Previous qualification",
    "Nationality", "Mother's qualification", "Father's qualification",
    "Mother's occupation", "Father's occupation",
]
ORDINAL = ["Application order"]  # 0 = prima scelta ... 9 = ultima (nel CSV osservati 0-6 e 9)
GRADES = [
    "Previous qualification (grade)", "Admission grade",
    "Curricular units 1st sem (grade)", "Curricular units 2nd sem (grade)",
]
AGE = ["Age at enrollment"]
UNITS = [  # conteggi di esami/unità, per semestre
    f"Curricular units {s} sem ({k})"
    for s in ("1st", "2nd")
    for k in ("credited", "enrolled", "evaluations", "approved", "without evaluations")
]
MACRO = ["Unemployment rate", "Inflation rate", "GDP"]  # uguali per tutti nello stesso periodo


def load_data(path=RAW_PATH):
    """Legge il CSV sistemando i problemi tecnici del file originale."""
    df = pd.read_csv(path, sep=";", encoding="utf-8-sig")   # sep ';' e BOM iniziale
    df.columns = df.columns.str.strip()                      # toglie il tab nascosto
    df = df.rename(columns={"Nacionality": "Nationality"})   # refuso
    return df


if __name__ == "__main__":
    df = load_data()
    coperte = BINARY + NOMINAL + ORDINAL + GRADES + AGE + UNITS + MACRO + [TARGET]
    assert sorted(coperte) == sorted(df.columns), "Gruppi di variabili incompleti"
    print(df.shape)
