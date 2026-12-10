# ==================================================================
#  TROVARE L'USCITA DA UN LABIRINTO  (esame del 05-06/02/2024)
# ==================================================================
#  INPUT  : file "labirinto.txt"
#             riga 1      -> coordinate iniziali del robot  "riga,colonna"
#             riga 2      -> coordinate dell'uscita         "riga,colonna"
#             righe 3...  -> mappa: 'X' = muro, ' ' = passaggio libero
#
#  OUTPUT : a video
#             "posizione iniziale: (r, c)"
#             "movimento 1: (r, c)", "movimento 2: (r, c)", ...
#             fino al raggiungimento della cella di uscita
# ==================================================================

import random

# ------------------------------------------------------------------
# Costanti
# ------------------------------------------------------------------
NOME_FILE = "labirinto.txt"

MURO = "X"        # cella non percorribile
VISITATA = "V"    # cella in cui il robot è già passato

# I 4 movimenti possibili, espressi come variazione di (riga, colonna).
# "Avanti/indietro/sinistra/destra" vengono interpretati come direzioni
# fisse sulla mappa: su, giù, sinistra, destra.
SPOSTAMENTI = [(-1, 0),   # su        (riga precedente)
               (1, 0),    # giù       (riga successiva)
               (0, -1),   # sinistra  (colonna precedente)
               (0, 1)]    # destra    (colonna successiva)


# ------------------------------------------------------------------
# Converte una stringa del tipo "14,9" nella tupla (14, 9)
# ------------------------------------------------------------------
def leggi_coordinate(testo):
    parti = testo.strip().split(",")       # "14,9\n" -> ["14", "9"]
    return (int(parti[0]), int(parti[1]))  # da stringhe a interi


# ------------------------------------------------------------------
# Legge il file e restituisce partenza, uscita e mappa.
# La mappa è una TABELLA: una lista di righe, dove ogni riga è
# una lista di caratteri, così che mappa[r][c] sia la cella (r, c).
# ------------------------------------------------------------------
def leggi_labirinto(nome_file):
    try:
        f = open(nome_file, "r")
    except FileNotFoundError:
        print("Errore: impossibile aprire il file", nome_file)
        exit()

    partenza = leggi_coordinate(f.readline())   # prima riga
    uscita = leggi_coordinate(f.readline())     # seconda riga

    mappa = []
    for riga in f:                    # le righe rimanenti sono la mappa
        riga = riga.rstrip("\n")      # tolgo SOLO l'a capo:
                                      # gli spazi sono passaggi, non vanno tolti!
        if riga != "":                # salto eventuali righe vuote finali
            mappa.append(list(riga))  # "X  X" -> ['X', ' ', ' ', 'X']
    f.close()

    return partenza, uscita, mappa


# ------------------------------------------------------------------
# Restituisce la lista delle celle adiacenti a (riga, colonna)
# in cui il robot può spostarsi: celle che NON sono un muro
# E che NON sono già state visitate.
# ------------------------------------------------------------------
def movimenti_possibili(mappa, riga, colonna):
    possibili = []
    for spostamento in SPOSTAMENTI:
        nuova_riga = riga + spostamento[0]
        nuova_colonna = colonna + spostamento[1]

        # Controllo di sicurezza: la cella deve stare dentro la tabella.
        # (Il bordo è sempre di mura, ma è meglio non fidarsi del file.)
        if 0 <= nuova_riga < len(mappa) and 0 <= nuova_colonna < len(mappa[nuova_riga]):
            cella = mappa[nuova_riga][nuova_colonna]
            if cella != MURO and cella != VISITATA:
                possibili.append((nuova_riga, nuova_colonna))
    return possibili


# ------------------------------------------------------------------
# Programma principale
# ------------------------------------------------------------------
def main():
    partenza, uscita, mappa = leggi_labirinto(NOME_FILE)

    # Lista richiesta dal testo: memorizza le celle da cui il robot è
    # ripartito, così da poter "tornare sui propri passi" (è una pila).
    elenco_movimenti = []

    riga = partenza[0]
    colonna = partenza[1]

    # Controllo dei dati: la partenza deve essere una cella libera
    if mappa[riga][colonna] == MURO:
        print("Errore: la posizione iniziale è su un muro")
        return

    print("posizione iniziale:", (riga, colonna))

    numero_movimento = 0

    # Il robot si muove finché non raggiunge l'uscita
    while (riga, colonna) != uscita:

        # 1) segno la cella corrente come visitata
        mappa[riga][colonna] = VISITATA

        # 2) individuo i movimenti possibili
        possibili = movimenti_possibili(mappa, riga, colonna)

        if len(possibili) > 0:
            # 3) salvo la cella corrente in fondo alla lista
            #    e scelgo a caso una delle celle raggiungibili
            elenco_movimenti.append((riga, colonna))
            nuova_cella = random.choice(possibili) # non serve choice, come altro si può fare?
            riga = nuova_cella[0]
            colonna = nuova_cella[1]
        else:
            # 4) vicolo cieco: torno all'ultima cella salvata.
            #    Se la lista è vuota sono tornato alla partenza
            #    senza trovare l'uscita: il labirinto non ha soluzione.
            if len(elenco_movimenti) == 0:
                print("Uscita non raggiungibile!")
                return
            ultima_cella = elenco_movimenti.pop()   # rimuove l'ultimo elemento
            riga = ultima_cella[0]
            colonna = ultima_cella[1]

        # Anche il ritorno indietro conta come movimento (vedi esempio)
        numero_movimento = numero_movimento + 1
        print("movimento " + str(numero_movimento) + ":", (riga, colonna))


main()
