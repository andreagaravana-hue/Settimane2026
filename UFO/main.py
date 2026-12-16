import csv
#Leggere e salver le info sugli avvistamenti
def leggi_storico (path_file_avvistamenti):

    with open(path_file_avvistamenti, 'r', encoding='utf-8') as f:
        reader = csv.DictReader (f, fieldnames=["data","ora","paese", "forma", "durata","descrizione"])
        record_ufo=list(reader)

    return record_ufo

#Trovare il paese con più avvistamenti
def paese_più_visitato(record_ufo):
    visite_paesi = dict()
    for record in record_ufo:
        if record["paese"] in visite_paesi:
            visite_paesi["paesi"]+=1
        else:
            visite_paesi["paese"]=1

    paese_alieno = max (visite_paesi, key = visite_paesi.get)

    return paese_alieno


#Trovare l'avvistamento di maggiore durata



dati = leggi_storico ("ufo_sightnings.csv")
print(dati)
paese = paese_più_visitato (dati)
print (paese)
