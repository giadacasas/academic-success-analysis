"""
clustering_utils.py
Funzioni riutilizzabili per K-Means e Mean-Shift (scelta dei parametri, adattamento, profili).
"""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, MeanShift, estimate_bandwidth
from sklearn.metrics import silhouette_score

RANDOM_STATE = 42


def scan_kmeans(X, k_values=range(2, 11), n_init=10, random_state=RANDOM_STATE):
    """K-Means per ogni K: inerzia, silhouette media e dimensione del cluster più piccolo.

    n_init va impostato esplicitamente: con k-means++ il valore di default 'auto'
    fa un solo avvio, mentre noi vogliamo più avvii e teniamo il migliore.
    """
    righe = []
    for k in k_values:
        km = KMeans(n_clusters=k, init="k-means++", n_init=n_init,
                    random_state=random_state).fit(X)
        righe.append({
            "K": k,
            "inerzia": km.inertia_,
            "silhouette": silhouette_score(X, km.labels_),
            "cluster più piccolo": int(np.bincount(km.labels_).min()),
        })
    tab = pd.DataFrame(righe).set_index("K")
    # calo percentuale dell'inerzia rispetto al K precedente (serve per leggere il gomito)
    tab["calo inerzia %"] = (-tab["inerzia"].pct_change() * 100)
    return tab


def stabilita_inerzia(X, k, seeds=range(20), n_init_list=(1, 10)):
    """Inerzia finale di K-Means al variare del seme, con diversi valori di n_init."""
    righe = []
    for n_init in n_init_list:
        ine = [KMeans(n_clusters=k, init="k-means++", n_init=n_init,
                      random_state=s).fit(X).inertia_ for s in seeds]
        righe.append({"n_init": n_init, "inerzia minima": min(ine), "inerzia massima": max(ine),
                      "valori distinti": len(set(np.round(ine, 1)))})
    return pd.DataFrame(righe).set_index("n_init")


def scan_meanshift(X, bandwidths, soglia_piccoli=20):
    """Mean-Shift per ogni bandwidth h: numero di cluster, silhouette e cluster molto piccoli.

    Si usa bin_seeding=True (i punti di partenza sono su una griglia di passo h):
    è l'accelerazione standard di scikit-learn, un'approssimazione rispetto a partire da ogni punto.
    """
    righe = []
    for h in bandwidths:
        lab = MeanShift(bandwidth=h, bin_seeding=True, n_jobs=-1).fit(X).labels_
        dim = np.bincount(lab)
        righe.append({
            "h": h,
            "n cluster": len(dim),
            "silhouette": silhouette_score(X, lab) if len(dim) > 1 else np.nan,
            f"cluster < {soglia_piccoli}": int((dim < soglia_piccoli).sum()),
            "cluster più grande": int(dim.max()),
        })
    return pd.DataFrame(righe).set_index("h")


def bandwidth_stimata(X, quantili=(0.1, 0.2, 0.3), random_state=RANDOM_STATE):
    """Stime automatiche della bandwidth (punto di partenza, da valutare criticamente)."""
    return {q: round(float(estimate_bandwidth(X, quantile=q, random_state=random_state, n_jobs=-1)), 2)
            for q in quantili}


def fit_kmeans(X, k, n_init=10, random_state=RANDOM_STATE):
    return KMeans(n_clusters=k, init="k-means++", n_init=n_init, random_state=random_state).fit(X)


def fit_meanshift(X, h):
    return MeanShift(bandwidth=h, bin_seeding=True, n_jobs=-1).fit(X)


def profilo_cluster(dati, etichette, colonne):
    """Medie delle variabili (in unità originali) e dimensione di ogni cluster, dal più grande al più piccolo."""
    d = dati[colonne].copy()
    d["cluster"] = np.asarray(etichette)
    tab = d.groupby("cluster").mean()
    tab["n"] = d.groupby("cluster").size()
    return tab.sort_values("n", ascending=False)
