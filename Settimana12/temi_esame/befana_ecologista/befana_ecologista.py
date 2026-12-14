
import csv


def elabora_regioni(path_file_regioni):
    # restituisce un dizionario {nome_regione: indicatore}

    mappa_regioni_dentro = {}
    with open(path_file_regioni, "r", encoding="utf-8") as f:
        righe = f.readlines()                 # lista di stringhe, una per riga
        for riga in righe: 
            riga = riga.rstrip()              # toglie il "\n" finale
            campi = riga.split(",")           # ["Veneto", "77.70"]
            nome_regione = campi[0]
            indicatore_regionale = campi[1]
            mappa_regioni_dentro[nome_regione] = float(indicatore_regionale)   # stringa -> numero

    return mappa_regioni_dentro

def elabora_province(path_file_province):
    # restituisce un dizionario {nome_provincia: record}, dove record è un dict con le 3 colonne
    #dati_province = []
    dati_province = dict()
    with open(path_file_province, "r", encoding="utf-8") as f:
        # il file non ha intestazione: i nomi delle colonne li diamo noi con fieldnames
        reader = csv.DictReader(f, fieldnames=["Regione", "Provincia", "Indicatore provinciale"])
        for record in reader:                 # record = {"Regione": ..., "Provincia": ..., "Indicatore provinciale": ...}
            provincia = record["Provincia"]
            dati_province[provincia] = record # chiave = nome provincia (unico)
        # NB: il reader va consumato DENTRO il with, fuori il file è già chiuso
        #dati_province = list(reader)
        #righe = f.readlines()
        #for riga in righe:
        #    record_provincia = dict()
        #    riga = riga.rstrip()
        #    campi = riga.split(",")
            # record_provincia = {
            #       "Regione" : ...,
            #       "Provincia" : ...,
            #       "Indicatore regionale" : ...
            #   }
            #record_provincia = {
            #    "Regione" : campi[0],
            #    "Provincia" : campi[1],
            #    "Indicatore regionale" : float(campi[2])
            #}
            #dati_province.append(record_provincia)
            #dati_province[campi[1]] = record_provincia
    
    return dati_province

def confronto_indicatori(provincia, mappa_regioni, dati_province):
    # restituisce i due indicatori e il dono per una provincia

    record_provincia = dati_province[provincia]
    regione = record_provincia["Regione"]
    i_provinciale = float(record_provincia["Indicatore provinciale"])   # DictReader legge stringhe
                                     
    i_regionale = float(mappa_regioni[regione])                         # già float, float() ridondante

    # i_provinciale > i_regionale ---> dolciume altrimenti carbone
    if i_provinciale > i_regionale:
        dono = "dolciume"
    else:
        dono = "carbone"                      # anche in caso di parità (es. Aosta)

    return i_provinciale, i_regionale, dono


# ---------------------------------------------------------------
# calcolo per tutte le province
# ---------------------------------------------------------------

def calcola_risultati(mappa_regioni, dati_province):
    # restituisce la lista dei risultati già ordinata: prima le province che hanno ricevuto il dolciume, poi quelle che hanno ricevuto il carbone

    risultati = []                                # creata UNA volta, fuori dal ciclo
    for provincia in dati_province:               # scorre le chiavi = nomi delle province
        record = dati_province[provincia]
        regione = record["Regione"]
        i_provinciale, i_regionale, dono = confronto_indicatori(provincia, mappa_regioni, dati_province)
        risultati.append((provincia, regione, i_provinciale, i_regionale, dono))   # tupla: nome per primo

    # divisione in due gruppi
    dolciume = []
    carbone = []
    for r in risultati:
        if r[4] == "dolciume":
            dolciume.append(r)
        else:
            carbone.append(r)

    dolciume.sort()                                  # tuple ordinate per primo elemento = nome provincia
    carbone.sort()

    # versione compatta con lambda (stesso risultato, una sola lista):
    # chiave = (False/True, nome): False (dolciume) prima di True (carbone), poi alfabetico
    # risultati.sort(key=lambda r: (r[4] == "carbone", r[0]))
    # return risultati

    return dolciume + carbone                        # concatena: prima le province che hanno ricevuto il dolciume, poi quelle che hanno ricevuto il carbone


# ---------------------------------------------------------------
# stampa dei risultati
# ---------------------------------------------------------------

def stampa_risultati(risultati):
    # :<28   -> testo a sinistra su 28 caratteri
    # :>8.1f -> numero a destra su 8 caratteri, 1 decimale
    for provincia, regione, i_prov, i_reg, dono in risultati:
        print(f"{provincia:<28}{regione:<25}{i_prov:>8.1f}{i_reg:>7.1f}    {dono}")
    

mappa_regioni = elabora_regioni("regioni.csv")
dati_province = elabora_province("province.csv")


# test su una singola provincia
provincia= 'Lucca'
i_provinciale, i_regionale, dono = confronto_indicatori(provincia, mappa_regioni, dati_province)

print(provincia, i_provinciale, i_regionale, dono)

risultati = calcola_risultati(mappa_regioni, dati_province)
stampa_risultati(risultati)

