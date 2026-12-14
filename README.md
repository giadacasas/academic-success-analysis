# Rendimento accademico e abbandono universitario: un'analisi con il clustering

Progetto per il corso **Principi e Modelli della Percezione**.


## Obiettivo

Il progetto applica un algoritmo di clustering non supervisionato a un dataset di studenti universitari, seguendo gli algoritmi: **K-Means** come metodo partizionale, con **Mean-Shift** come metodo basato sulla densità.

La domanda di partenza è se il solo rendimento dei primi due semestri, cioè il numero di unità curricolari approvate e il voto medio, basti a far emergere gruppi di studenti con percorsi simili. I gruppi trovati dal modello vengono poi confrontati con l'esito finale (`Target`: abbandono, in corso, laureato), che **non** entra nell'input del clustering: i cluster sono etichette assegnate dal modello, non classi reali.

Il lavoro mette in parallelo due piani. Il primo è analitico: scelta delle variabili, standardizzazione, scelta del numero di cluster, profili dei gruppi. Il secondo è percettivo: le scelte di visualizzazione seguono i principi della Gestalt (similarità, prossimità, racchiusura, connessione, buona forma).

## Numeri chiave

| Indicatore | Valore |
|---|---|
| Studenti (righe) e variabili | 4.424 × 36 più `Target` |
| Valori mancanti e righe duplicate | 0 e 0 |
| Classi di `Target` | Laureato 2.209 (49,9%), Abbandono 1.421 (32,1%), In corso 794 (17,9%) |
| Variabili usate dal clustering | 4 (unità approvate e voto medio, per ciascun semestre) |
| Studenti con 0 unità approvate in entrambi i semestri | 676 (15,3%) |
| Di questi, senza unità iscritte | 180 (77 abbandoni, 75 laureati, 28 in corso) |
| Quota di 0 nel voto del 1° e 2° semestre | 16,2% e 19,7% |
| Separazione del voto 0 dalla media degli altri | 2,62 e 2,44 unità standardizzate |

## Risultati dell'analisi esplorativa

I risultati del clustering verranno aggiunti dopo le sezioni 6-9 del notebook. Per ora sono disponibili quelli dell'analisi esplorativa (sezione 5), in sintesi:

- Lo 0 nel voto coincide con 0 unità approvate (718 e 870 studenti nei due semestri): non è un voto basso e crea un salto tra 0 e circa 10 (sezioni 3.3 e 4.4).
- Le classi di `Target` si distinguono soprattutto per la quota di studenti con 0 unità approvate (abbandoni 40,1% e 51,2%, laureati 3,5% e 3,4%); tra chi ha almeno un'unità approvata, abbandono e studenti ancora iscritti hanno voti quasi uguali (12,12 e 12,22 nel 1° semestre).
- Il calo medio dei voti degli abbandoni tra 1° e 2° semestre (7,26 → 5,90) dipende quasi interamente dall'aumento di chi ha 0 unità approvate: tra chi ha almeno un'unità approvata la media resta stabile (12,12 → 12,08).

Tabelle e grafici sono nella sezione 5 del notebook.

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
│   └── processed/             # (previsto) dati elaborati
├── scripts/
│   ├── data_prep.py           # lettura (sep ';', BOM, nomi), gruppi di variabili, maschere
│   ├── plotting.py            # stile grafico coerente (Gestalt)
│   └── clustering_utils.py    # K-Means / Mean-Shift, silhouette, profili
├── images/                    # PNG dei grafici (usati anche nelle slide)
├── outputs/                   # tabelle dei risultati (profili cluster, metriche)
└── docs/                      
    ├── presentazione.pptx
    └── relazione.docx
```


## Dataset

- **Nome:** Predict Students' Dropout and Academic Success
- **Fonte:** UCI Machine Learning Repository, dataset n. 697
- **Contenuto:** 4.424 studenti, 36 variabili più la variabile `Target`
- **Origine:** Instituto Politécnico de Portalegre (Portogallo); studenti iscritti a 17 corsi undergraduate tra gli anni accademici 2008/09 e 2018/19
- **Licenza dei dati:** CC BY 4.0
- **File in questa repo:** `data/raw/data.csv`, copia non modificata del file originale

**Citazione:**

Realinho, V., Vieira Martins, M., Machado, J., & Baptista, L. (2021). Predict Students' Dropout and Academic Success [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89.

## Provenienza e affidabilità dei dati

**Da dove vengono.** Il dataset è pubblicato sul repository UCI, che ne ospita anche la documentazione. Nel notebook viene letto dal file locale `data/raw/data.csv`, copia non modificata dell'originale.

**Cosa descrive una riga.** Ogni riga è uno studente iscritto a uno dei 17 corsi undergraduate dell'Instituto Politécnico de Portalegre, in anni accademici compresi tra il 2008/09 e il 2018/19. Le variabili coprono il percorso precedente (`Previous qualification`, `Admission grade`), l'iscrizione (`Course`, `Application mode`, `Application order`, `Age at enrollment`), la condizione socioeconomica (`Scholarship holder`, `Debtor`, `Tuition fees up to date`), il rendimento nei due semestri (unità curricolari e voto medio) e tre indicatori macroeconomici uguali per tutti nello stesso periodo. La variabile `Target` è l'esito finale (vedi sotto come è definito).

**Come è definito `Target`.** Secondo l'articolo che descrive il dataset (Realinho et al., 2022), ogni studente è classificato in base alla sua situazione alla fine della durata normale del corso (3 anni, 4 per Infermieristica). *Dropout* include anche chi cambia corso o istituto, indipendentemente da quando avviene: non significa quindi sempre aver lasciato l'istruzione superiore. *Enrolled* (nelle figure "In corso") indica chi risulta ancora iscritto alla fine della durata normale; *Graduate* chi risulta laureato a quella data.

**Quanto sono validi.** Il dataset è reale e documentato, ma ha tre limiti da dichiarare:

- È **osservazionale**: descrive associazioni, non consente conclusioni causali.
- È **locale e datato**: un solo istituto e studenti iscritti in anni accademici diversi (2008/09-2018/19), mescolati nello stesso dataset, quindi i risultati non si generalizzano automaticamente ad altri atenei o ad altri periodi.
- Alcune variabili sono **codici-etichetta** (`Course`, `Application mode`, `Marital status`, le professioni e le qualifiche dei genitori) e non hanno un ordine numerico naturale: non vanno usate in un calcolo di distanza. Nel dataset il numero di codici distinti resta ampio (17 corsi e 18 modalità di iscrizione), quindi raggrupparli in poche categorie richiederebbe un lavoro a parte.

**Come sono stati controllati.** Prima di qualsiasi analisi sono stati svolti questi controlli:

1. **Integrità dell'intestazione:** separatore `;`, carattere nascosto (BOM) all'inizio del file, un tab finale su `Daytime/evening attendance` e il refuso `Nacionality` corretto in `Nationality`. I controlli sono in `scripts/data_prep.py`.
2. **Valori mancanti e righe duplicate:** 0 e 0 su 4.424 righe e 37 colonne.
3. **Intervalli dei valori:** i voti di qualifica e ammissione vanno da 95 a 190; i voti semestrali da 0 a 18,88 e 18,57; l'età da 17 a 70 anni.
4. **Valori strutturali:** lo 0 nei voti semestrali coincide esattamente con 0 unità approvate (718 casi nel 1° semestre, 870 nel 2°), quindi non è un voto ma un'assenza di esami superati. Questo controllo ha guidato le decisioni delle sezioni 4 e 5.
5. **Ridondanza:** quattro coppie di variabili tra i due semestri superano |r| > 0,8 (*credited* 0,94, *enrolled* 0,94, *approved* 0,90, *grade* 0,84), da tenere presente perché due variabili quasi uguali pesano doppio in una distanza.

## Metodo

1. **Scelta delle variabili.** Il clustering usa quattro variabili: unità approvate e voto medio per il 1° e il 2° semestre. Restano fuori `Target`, le variabili sensibili come genere e nazionalità (usate solo dopo, per descrivere i gruppi), i codici-etichetta e gli indicatori macroeconomici.
2. **Preparazione.** Standardizzazione con `StandardScaler` ($z = (x-\mu)/\sigma$), calcolata separatamente per ogni scenario, perché media e deviazione standard cambiano quando si escludono studenti.
3. **Il voto 0.** Lo 0 nei voti non è un valore ordinario, quindi il trattamento è dichiarato e verificato. L'analisi principale (**A**) lascia i dati intatti e lascia che l'algoritmo isoli, se vuole, il gruppo senza unità approvate; a valle si esegue il controllo (**C**), che isola quel gruppo con una regola e raggruppa i restanti 3.512 studenti con voto positivo in entrambi i semestri. La sostituzione del voto 0 (**B**) è scartata, per non introdurre valori che non esistono nei dati.
4. **Algoritmi.** K-Means come metodo partizionale e Mean-Shift come metodo basato sulla densità, con la scelta dei parametri guidata dal metodo del gomito e dal coefficiente di silhouette.
5. **Valutazione.** Silhouette, profili medi dei cluster e confronto con `Target`, con l'avvertenza che le classi sono sbilanciate.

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

- **Nessuna conclusione causale.** Il dataset è osservazionale: i gruppi descrivono somiglianze, non cause dell'abbandono.
- **Il voto 0 è un'assenza, non un voto.** Mescolarlo con i voti veri falsa medie, mediane e distanze; il progetto lo dichiara e lo verifica, ma il problema resta.
- **Le classi di `Target` sono sbilanciate** (49,9% / 32,1% / 17,9%), quindi il confronto con i cluster va letto tenendo conto delle dimensioni.
- **Il rendimento dei primi due semestri descrive solo una parte del percorso.** Fattori personali, economici e didattici non sono nel dataset.
- **Un solo istituto e iscritti tra il 2008/09 e il 2018/19:** i risultati non si generalizzano senza verifica su altri dati di altre università.
- **`Target` ha una definizione specifica:** la classe è assegnata alla fine della durata normale del corso e *Dropout* include i cambi di corso o istituto, quindi "abbandono" non equivale sempre a "ha lasciato l'università".
- **I cluster sono etichette del modello**, non categorie reali: cambiano con la scelta delle variabili, della standardizzazione e dei parametri.

## Fonti

- Dataset: [Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success), UCI Machine Learning Repository (CC BY 4.0).
- Realinho, V., Vieira Martins, M., Machado, J., & Baptista, L. (2021). *Predict Students' Dropout and Academic Success* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5MC89.
- Articolo che descrive il dataset: Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). Predicting Student Dropout and Academic Success. *Data*, 7(11), 146. https://doi.org/10.3390/data7110146

## Licenze

- **Codice:** licenza MIT (vedi il file `LICENSE`).
- **Dati:** CC BY 4.0, con attribuzione agli autori del dataset (vedi sopra).
