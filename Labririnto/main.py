import random
#Leggere informazioni su labirinto, partenza e arrivo
def leggi_labirinto (path_file_labirinto):

    with open (path_file_labirinto, "r", encoding = 'utf-8') as f:
        partenza = f.readline()
        partenza = partenza.rstrip()
        coordinate_partenza = partenza.split(",")
        coordinate_partenza = (int(coordinate_partenza[0]), int(coordinate_partenza[1]))
        arrivo = f.readline()
        arrivo = arrivo.rstrip()
        coordinate_arrivo = arrivo.split(",")
        coordinate_arrivo = (int(coordinate_arrivo[0]), int(coordinate_arrivo[1]))

        mappa_labirinto = dict()

        for indice_riga, riga in enumerate(f):
            print (indice_riga, riga)
            riga = riga.rstrip()
            for indice_colonna, carattere in enumerate (riga):
                print (indice_colonna, carattere)

                mappa_labirinto[(indice_riga, indice_colonna)] = carattere

    return coordinate_partenza, coordinate_arrivo, mappa_labirinto

           

#Mappare i movimenti possibili da una posizione
def movimenti_possibili (posizione, labirinto):

    delta = [(0,1), (1,0), (0,-1), (-1,0)]
    possibili = []
    x = posizione[0]
    y = posizione[1]
    for dx, dy in delta:
        if labirinto [(x+dx,y+dy)] == " ":
            possibili.append ((x+dx,y+dy))

    return possibili

#Cosa fa il robot in un passo

def passo_robot (posizione, mappa):
    mappa[posizione]= "V"
    possibili = movimenti_possibili (posizione, mappa)
    elenco_movimenti = []
    if len(possibili) > 0:
        elenco_movimenti.append(posizione)
        posizione=random.choice(possibili)
        print(posizione)
    else:
        posizione = elenco_movimenti.pop()

    return posizione


#Esplorazione iterativa

def esplorazione (partenza, arrivo, mappa):

    posizione = partenza

    conta_movimenti = 0

    while posizione != arrivo:
        conta_movimenti += 1
        print(f"movimento {conta_movimenti}: {posizione}")
        posizione=passo_robot(posizione, mappa)

        


#Appuntare i movimenti



#Visualizzare la mappa
def visualizza_mappa (mappa):
    




partenza, arrivo, mappa = leggi_labirinto ("labirinto.txt") 

esplorazione (partenza, arrivo, mappa)