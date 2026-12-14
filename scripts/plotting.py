"""
plotting.py
Stile grafico condiviso (principi Gestalt): una sola palette per tutto il progetto.
"""
import matplotlib.pyplot as plt

from data_prep import FEATURES_A

# Colore saturo riservato all'anomalia strutturale dello 0 (stesso in tutte le figure)
ACCENT_ZERO = "#C0392B"
NEUTRAL = "#9A9A9A"        # grigio neutro: il "resto" della distribuzione
NEUTRAL_BAR = "#8FA3B0"

TARGET_ORDER = ["Dropout", "Enrolled", "Graduate"]
TARGET_LABELS = {
    "Dropout": "Abbandono (Dropout)",
    "Enrolled": "In corso (Enrolled)",
    "Graduate": "Laureato (Graduate)",
}
# Tre tinte non sature e lontane dal rosso d'accento (similarità)
TARGET_COLORS = {
    "Dropout": "#6C5B9E",
    "Enrolled": "#C9B06B",
    "Graduate": "#6B98B3",
}
LABELS_IT = {
    FEATURES_A[0]: "Unità approvate — 1° sem.",
    FEATURES_A[1]: "Voto medio — 1° sem.",
    FEATURES_A[2]: "Unità approvate — 2° sem.",
    FEATURES_A[3]: "Voto medio — 2° sem.",
}


def clean_axes(ax):
    """Toglie i bordi superflui (chart junk)."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return ax


def tick_label(target):
    """Etichetta su due righe per l'asse x."""
    return TARGET_LABELS[target].replace(" (", "\n(")
