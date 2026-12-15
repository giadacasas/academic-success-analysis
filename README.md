# Rendimento accademico e abbandono universitario: un'analisi con il clustering

Progetto per il corso **Principi e Modelli della Percezione**.

## Obiettivo

Il progetto applica un algoritmo di clustering non supervisionato a un dataset di studenti universitari, seguendo gli algoritmi: **K-Means** come metodo partizionale principale, con **Mean-Shift** come metodo basato sulla densità.

La domanda di ricerca verifica se il **solo rendimento nei primi due semestri** — numero di unità curricolari approvate e voto medio del 1° e del 2° semestre (`FEATURES_A`) — sia sufficiente a far emergere gruppi di studenti con traiettorie accademiche distinte. 
La variabile d'esito (`Target`: *Dropout*, *Enrolled*, *Graduate*) **non** viene fornita agli algoritmi di clustering, ma utilizzata esclusivamente *a posteriori* per valutare e interpretare i gruppi individuati.

L'analisi integra due prospettive complementari:
- **Piano metodologico e analitico:** pulizia e qualità dei dati, gestione dello zero strutturale nei voti, standardizzazione, scelta dei parametri ($K$ e bandwidth $h$), analisi di sensibilità su sottoinsiemi e validazione su variabili esterne.
- **Piano percettivo (Principi della Gestalt):** lettura del funzionamento geometrico degli algoritmi e progettazione delle visualizzazioni secondo i principi di *similarità*, *prossimità*, *racchiusura (enclosure)*, *chiusura*, *buona continuazione*, *connessione* e *buona forma*.


## Struttura della repository

```
.
├── README.md
├── LICENSE                    # licenza del codice (MIT)
├── requirements.txt           # librerie usate dal progetto
├── .gitignore
├── analisi_dropout_clustering.ipynb   # notebook narrato, già eseguito
├── data/
│   ├── raw/data.csv           # originale UCI, intatto
├── scripts/
│   ├── data_prep.py           # lettura (sep ';', BOM, nomi), gruppi di variabili, maschere
│   ├── plotting.py            # stile grafico coerente (Gestalt)
│   └── clustering_utils.py    # K-Means / Mean-Shift, scansione parametri e profili
├── images/                    # PNG dei grafici
└── docs/                      
    ├── presentazione.pptx
```


## Dataset

- **Nome:** Predict Students' Dropout and Academic Success
- **Fonte:** UCI Machine Learning Repository, dataset n. 697
- **Contenuto:** 4.424 studenti, 36 variabili più la variabile `Target`
- **Origine:** Instituto Politécnico de Portalegre (Portogallo); studenti iscritti a 17 corsi undergraduate tra gli anni accademici 2008/09 e 2018/19
- **Licenza dei dati:** CC BY 4.0
- **File in questa repo:** `data/raw/data.csv`, copia non modificata del file originale
- **Distribuzione di `Target` (non bilanciata):**
  - `Graduate` (laureato): **2.209** (49,9%)
  - `Dropout` (abbandono o trasferimento): **1.421** (32,1%)
  - `Enrolled` (ancora in corso): **794** (17,9%)

**Citazione:**

Realinho, V., Vieira Martins, M., Machado, J., & Baptista, L. (2021). Predict Students' Dropout and Academic Success [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89.

## Provenienza e affidabilità dei dati

**Da dove vengono.** Il dataset è pubblicato sul repository UCI, che ne ospita anche la documentazione. Nel notebook viene letto dal file locale `data/raw/data.csv`, copia non modificata dell'originale.

**Cosa descrive una riga.** Ogni riga è uno studente iscritto a uno dei 17 corsi undergraduate dell'Instituto Politécnico de Portalegre, in anni accademici compresi tra il 2008/09 e il 2018/19. Le variabili coprono il percorso precedente (`Previous qualification`, `Admission grade`), l'iscrizione (`Course`, `Application mode`, `Application order`, `Age at enrollment`), la condizione socioeconomica (`Scholarship holder`, `Debtor`, `Tuition fees up to date`), il rendimento nei due semestri (unità curricolari e voto medio) e tre indicatori macroeconomici uguali per tutti nello stesso periodo. La variabile `Target` è l'esito finale.

**Quanto sono validi.** Il dataset è reale e documentato, ma ha tre limiti da dichiarare:

- È **osservazionale**: descrive associazioni, non consente conclusioni causali.
- È **locale e datato**: un solo istituto e studenti iscritti in anni accademici diversi (2008/09-2018/19), mescolati nello stesso dataset, quindi i risultati non si generalizzano automaticamente ad altri atenei o ad altri periodi.
- Alcune variabili sono **codici-etichetta** (`Course`, `Application mode`, `Marital status`, le professioni e le qualifiche dei genitori) e non hanno un ordine numerico naturale: non vanno usate in un calcolo di distanza. Nel dataset il numero di codici distinti resta ampio (17 corsi e 18 modalità di iscrizione), quindi raggrupparli in poche categorie richiederebbe un lavoro a parte.

**Come sono stati controllati.** Prima di qualsiasi analisi sono stati svolti questi controlli:

1. **Integrità dell'intestazione:** separatore `;`, carattere nascosto (BOM) all'inizio del file, un tab finale su `Daytime/evening attendance` e il refuso `Nacionality` corretto in `Nationality`. I controlli sono in `scripts/data_prep.py`.
2. **Valori mancanti e righe duplicate:** 0 e 0 su 4.424 righe e 37 colonne.
3. **Intervalli dei valori:** i voti di qualifica e ammissione vanno da 95 a 190; i voti semestrali da 0 a 18,88 e 18,57; l'età da 17 a 70 anni.
4. **Valori strutturali:** lo 0 nei voti semestrali coincide esattamente con 0 unità approvate (718 casi nel 1° semestre, 870 nel 2°), quindi non è un voto ma un'assenza di esami superati. Questo controllo ha guidato le decisioni delle sezioni 4 e 5.

## Scenari analizzati

Dai risultati dell'analisi esplorativa emerge che `voto == 0` coincide esattamente con `approvate == 0` (718 studenti nel 1° semestre, 16,2%; 870 nel 2°, 19,7%), generando un salto netto tra `0` e i voti positivi ($\ge 9,8$) pari a **2,62** deviazioni standard nel 1° semestre e **2,44** nel 2°. Inoltre, tra i 676 studenti con 0 unità approvate in entrambi i semestri, **180** non risultano iscritti ad alcuna unità didattica (e concentrano tutti i 75 laureati del gruppo a zero esami).

Per valutare la robustezza dei risultati rispetto a queste discontinuità, il clustering viene confrontato su quattro partizioni:

| Scenario | Campione ($n$) | Descrizione e ruolo | Algoritmo e parametri |
|---|---|---|---|
| **S1** (Principale) | **4.424** (100,0%) | Tutti gli studenti, dati originali standardizzati (Opzione A) | K-Means ($K = 5$) · Mean-Shift ($h = 1,6$) |
| **S2** (Sensibilità) | **4.244** (95,9%) | Esclusi i 180 studenti senza unità iscritte in entrambi i semestri | K-Means ($K = 5$) |
| **S3** (Descrizione) | **180** (4,1%) | Solo studenti con 0 unità iscritte in entrambi i semestri (rendimento identicamente 0) | Escluso dal clustering (descritto a parte) |
| **S_C** (Controllo C) | **3.512** (79,4%) | Solo studenti con $\ge 1$ unità approvata in entrambi i semestri (esclusi i 912 con almeno uno zero) | K-Means ($K = 3$) |

## Metodo

1. **Selezione delle variabili e preparazione (`scripts/data_prep.py`):** si utilizza il set `FEATURES_A` (4 variabili numeriche di rendimento nei primi due semestri), escludendo i codici nominali (incompatibili con la distanza euclidea), le variabili macroeconomiche di coorte e `Target`. Le variabili vengono standardizzate ($z$-score) prima del clustering.
2. **Gestione dello zero strutturale e scenari di sensibilità:** si adotta come analisi principale l'**Opzione A** (dati originali standardizzati) su **`S1`** (tutti i 4.424 studenti), confrontandola con **`S2`** (4.244 studenti, esclusi i 180 senza unità iscritte, descritti separatamente in **`S3`**) e con il **Controllo C** (`S_C`, 3.512 studenti con almeno un'unità approvata in entrambi i semestri, isolando a monte i 912 casi con almeno uno zero).
3. **Algoritmi e scelta dei parametri (`scripts/clustering_utils.py`):**
   - **K-Means** (algoritmo principale, con `k-means++` e `n_init=10`): scelto $K = 5$ per `S1` e `S2` (gomito sull'inerzia e massimo locale della silhouette $= 0,502$) e $K = 3$ per il controllo `C` (silhouette $= 0,359$).
   - **Mean-Shift** (confronto basato sulla densità): scelta bandwidth $h = 1,6$ su `S1` (5 cluster senza micro-gruppi $< 20$ studenti, silhouette $= 0,660$).
4. **Valutazione e visualizzazione (`scripts/plotting.py`):** confronto *a posteriori* dei cluster con `Target` (distribuzioni condizionate, *Lift*, ARI, NMI) e analisi delle variabili esterne ($\eta^2$ e $V$ di Cramér). I grafici applicano i principi della Gestalt (*similarità* cromatica, *prossimità* ed *enclosure* sugli zeri, *connessione* tra semestri, *posizione su scala comune*).

---

## Principali risultati

### 1. I 5 profili individuati su S1 (K-Means, $K = 5$, inerzia $J = 1.873,3$, silhouette $= 0,502$)

| Cluster | Profilo | Studenti ($n$) | Quota | Appr. 1° / 2° sem. (media) | Voto 1° / 2° sem. (media) | Composizione `Target` prevalente |
|---|---|---:|---:|---|---|---|
| **C0** | Rendimento alto e costante | 2.005 | 45,3% | 6,25 / 6,30 | 13,27 / 13,28 | **80,2% Graduate** (lift $1,61\times$) · 8,1% Dropout |
| **C1** | Rendimento medio-basso | 1.317 | 29,8% | 3,98 / 3,59 | 11,96 / 11,91 | 36,1% Dropout · **34,7% Enrolled** (lift $1,94\times$) · 29,2% Graduate |
| **C2** | Nessuna unità approvata | 716 | 16,2% | 0,00 / 0,10 | 0,00 / 0,65 | **79,6% Dropout** (lift $2,48\times$) · 10,6% Graduate (75 su 76 da S3) |
| **C3** | Crollo al 2° semestre | 194 | 4,4% | 2,56 / 0,00 | 11,84 / 0,00 | **93,3% Dropout** (lift $2,91\times$) · **0,0% Graduate** |
| **C4** | Carico molto elevato | 192 | 4,3% | 13,25 / 11,41 | 12,86 / 12,75 | **73,4% Graduate** (lift $1,47\times$) · 16,7% Dropout |

### 2. Sintesi delle evidenze (sezioni 5–11)

- **Accordo *a posteriori* con `Target`:** pur senza usare etichette in addestramento, K-Means su `S1` raggiunge $\text{ARI} = 0,2666$ e $\text{NMI} = 0,2759$ ($\text{ARI} = 0,2851$ su `S2`). I due gruppi critici (`C3` e `C2`) concentrano complessivamente oltre metà di tutti gli abbandoni del dataset; rimuovendo `S3` (scenario `S2`), il gruppo senza esami approvati (`S2_2`, $n = 537$) sale al **91,8% di Dropout**.
- **Stabilità rispetto a S3:** la partizione è pressoché invariante alla rimozione dei 180 studenti senza unità iscritte ($\text{ARI}_{\text{S1 vs S2}} = 0,9963$; il 99,9% degli studenti comuni mantiene lo stesso profilo). Gli studenti di `S3` hanno voti d'ingresso superiori alla media (`Admission grade` 135,72 vs 126,61) e il 41,7% di laureati, confermando l'opportunità di non trattarli come insuccessi agli esami.
- **Confronto K-Means vs Mean-Shift ($h = 1,6$):** Mean-Shift individua anch'esso 5 gruppi (silhouette $= 0,660$) e concorda sui regimi estremi (nessuna approvata, crollo al 2° semestre, carico estremo), ma unisce la fascia attiva centrale in un unico grande cluster (`MS0`, $n = 3.453$, $\text{ARI} = 0,1669$), mostrando che la soglia tra `C0` e `C1` attraversa una nube continua priva di valli di densità nette (confermato anche dal `Controllo C`, silhouette $= 0,359$).
- **Variabili di input ed esterne (sezione 9):** in `S1` dominano i voti medi ($\eta^2 = 94,7\%$ e $91,4\%$) per effetto del salto dallo zero; nel `Controllo C` prevalgono invece le unità approvate ($\eta^2 = 63,7\%$ e $55,1\%$). Sulle variabili esterne, i gruppi differiscono soprattutto per corso di laurea ($V = 0,341$), regolarità nel pagamento delle tasse ($V = 0,312$: 97,0% in `C0` vs ~70% in `C2`/`C3`), borsa di studio ($V = 0,270$), età ($\eta = 0,256$) e genere ($V = 0,245$). Inoltre `C4` risulta composto in larga parte da studenti adulti (età media 28,5 anni) con crediti convalidati (media 9,67 nel 1° semestre e 7,82 nel 2°).

---

## Come riprodurre

Il notebook è stato eseguito con Python 3.15.3 (pandas 3.1.2, numpy 2.5.5). Le librerie usate sono elencate in `requirements.txt`.

```bash
git clone <url-della-repo>
cd <nome-della-repo>
python -m venv .venv
source .venv/bin/activate          # su Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook analisi_dropout_clustering.ipynb
```


## Limiti

- **Nessuna conclusione causale.** Il dataset è osservazionale: i cluster (gruppi) sono ipotesi analitiche descrittive, non cause dell'abbandono.
- **Il voto 0 è un'assenza, non un voto.** Mescolarlo con i voti veri falsa medie, mediane e distanze; il progetto lo dichiara e lo verifica, ma il problema resta. L'assenza di esami superati entra due volte nella distanza euclidea (`approved == 0` e `grade == 0`), creando un salto di oltre 2,4 deviazioni standard rispetto ai voti positivi ($\ge 9,8$); inoltre le variabili tra 1° e 2° semestre sono fortemente correlate ($|r| = 0,90$ per le unità approvate e $|r| = 0,84$ per i voti).
- **Informazioni amministrative incomplete su `S3`:** dal solo file CSV non è possibile stabilire perché i 180 studenti senza unità iscritte presentino il 41,7% di laureati (es. riconoscimento totale di crediti pregressi o mobilità), motivando la loro separazione nello scenario `S3`.
- **`Target` ha una definizione specifica:** la classe è assegnata alla fine della durata normale del corso e *Dropout* include anche i cambi di corso o istituto, quindi "abbandono" non equivale sempre a "ha lasciato l'università".

## Fonti

- Dataset: [Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success), UCI Machine Learning Repository (CC BY 4.0).
- Realinho, V., Vieira Martins, M., Machado, J., & Baptista, L. (2021). *Predict Students' Dropout and Academic Success* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89.
- Articolo che descrive il dataset: Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). Predicting Student Dropout and Academic Success. *Data*, 7(11), 146. https://doi.org/10.3390/data7110146

## Licenze

- **Codice:** licenza MIT (vedi il file `LICENSE`).
- **Dati:** CC BY 4.0, con attribuzione agli autori del dataset (vedi sopra).
