#capacita = [
#    {"nodo1": "N01"
#    "nodo2": "N02"
#    "capacità": 100 },
#    {"nodo1": "N02"
#    "nodo2": "N03"
#   "capacità": 80}
#]

#capacita = {
#   ("N01", "N02"): 100,
#  ("N02", "N03"): 80
#}

#capacità come lista di dizionari con nodi e capacità oppure come dizionario che utilizza tupple come chiavi e la capacita come valore
#messe in ordine qua sopra rispettivamente

#Leggo i due file dentro le due liste di dizionari, uso delle funzioni ceh definisco io

def leggi_file (nome_file):
    lista=[]
    with open(nome_file, 'r', encoding='utf-8') as f:
        for line in f:
            campi = line.rstrip('\n').split(';')
            lista.append(
                {
                    "nodo1": campi[0],
                    "nodo2": campi[1],
                    "valore": int(campi[2])
                }
            )
        return lista


capacita = leggi_file ("collegamenti.txt")
carichi = leggi_file ("misure.txt")

print (capacita)
print()
print (carichi)

report = open ("report.txt", "w", encoding = "utf-8")
report.write(f"Collegamenti totali {len(capacita)}\n")
#oppure posso sempre portare nel file report usando:
print("Misure lette: ", len(carichi), file=report)

#calcolare per ogni nodo il carico totale associato
#sommando tutti i carichi dei collegamenti in cui il nodo compare
#nel mentre mi calcolo l carico_tot massimo

nodi = set()

for collegamento in capacita:
    nodi.add(collegamento["nodo1"])
    nodi.add(collegamento["nodo2"])

print ()
print (nodi)

max_carico_tot = 0

for nodo in nodi:
    carico_tot = 0
    
    for carico in carichi:
        if carico ["nodo1"]==nodo or carico ["nodo2"]==nodo:
            carico_tot = carico_tot +carico["valore"]
    if carico_tot > max_carico_tot:
        max_carico_tot = carico_tot
    print(f"Carico del nodo {nodo} = {carico_tot}", file = report)
print (f"Carico totale massimo: {max_carico_tot}", file = report)


for capac in capacita:
    if capac["nodo1"]==carico["nodo1"] and capac["nodo2"]==capacita["nodo2"]:
        if capac["valore"]< carico["valore"]:
            print (capacita["nodo1"], capacita["nodo2"], "Sovraccarico")