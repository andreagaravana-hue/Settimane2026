
# SHE SELLS SEA SHELLS BY THE SEA SHORE
# (Esame proposto il 20/02/2024)
# Miss Shelley ha deciso di vendere la sua collezione di conchiglie marine sulla riva del mare. Ogni conchiglia ha un prezzo e ha deciso di tentare potenziali acquirenti con offerte. Ad esempio, chiunque compri due conchiglie Abalone riceverà una conchiglia Drupe in regalo.

# Il file prices.dat contiene l'elenco delle conchiglie e il loro prezzo unitario. Il file è composto da più righe, il formato di ogni riga è conchiglia: prezzo. Il nome della conchiglia non contiene spazi. Il prezzo è in euro e può contenere centesimi di euro.
# Il file offers.dat contiene le offerte. Il file è composto da più righe, il formato di ogni riga è conchiglia1 conchiglia2 ... conchigliaN: conchiglia. Ogni riga specifica le conchiglie che devono essere acquistate per ricevere quella in regalo. Ad esempio, se chiunque compri due conchiglie Abalone riceve una conchiglia Drupe in regalo, il file conterrà la riga Abalone Abalone: Drupe. Nota: né le conchiglie che hanno generato un regalo né quelle ricevute possono generare ulteriori regali.
# Il file cart.dat contiene l'elenco delle conchiglie che il cliente desidera acquistare. Il file è composto da più righe, ogni riga contiene il nome di una conchiglia.

# Scrivi un programma che calcola il prezzo finale del carrello, senza considerare le conchiglie che il cliente potrebbe ricevere gratuitamente.
# Il programma dovrebbe visualizzare una riga per ogni offerta corrispondente nel formato Acquistando conchiglia1, conchiglia2, ..., conchigliaN; hai ricevuto conchigliaX in regalo, e il prezzo finale nel formato: Prezzo finale: x.yy EUR

# Ad esempio, con i file di input forniti, se il carrello contiene 6 conchiglie Nautilus, il prezzo finale è solo di 14,95 EUR (cioè 2,99 x 5), perché 1 conchiglia Nautilus è in regalo se un cliente ne acquista 4 ("paghi 4 e ne ottieni 5": Nautilus_Shell Nautilus_Shell Nautilus_Shell Nautilus_Shell: Nautilus_Shell).

# Esempio
# File prices.dat
# Abalone: 19.99
# Melo_Melo: 4.99
# Murex: 2.5
# Nautilus_Shell: 2.99
# Oyster_Shell: .5
# Sand_Dollar: 2.5
# Small_Strombus_Gigas: 2500
# Venus_Comb: 75
# File offers.dat
# Abalone Abalone: Drupe
# Conus_Gloriamaris: Cowrie
# Nautilus_Shell Nautilus_Shell Nautilus_Shell Nautilus_Shell: Nautilus_Shell
# Murex Murex Murex: Oyster_Shell
# File cart.dat
# Nautilus_Shell
# Nautilus_Shell
# Nautilus_Shell
# Abalone
# Drupe
# Abalone
# Nautilus_Shell
# Nautilus_Shell
# Nautilus_Shell
# Output del programma
# Acquistando Abalone, Abalone; hai ricevuto Drupe in regalo
# Acquistando Nautilus_Shell, Nautilus_Shell, Nautilus_Shell, Nautilus_Shell; hai ricevuto Nautilus_Shell in regalo
# Prezzo finale: 58.91 EUR
################################################################################################################################
################################################################################################################################
# Carico i dati
# per ogni offerta controllo se è applicabile (cioè se le conchiglie richieste per applicare l'offerta sono nel carrello).
# Inotre devo sapere se c'è il regalo dentro al carrello, perché se sì, il suo prezzo non va considerato nel conto.
# Inoltre serve un contenitore d'appoggio per tenere in considerazione le conchiglie del carrello che sono già state coinvolte in un'offerta
# Attention to: applico le offerte una per volta ed in ordine.
#               Cosa succede se un'offerta è applicabile più volte?
#               Cosa succede se un'offerta mischia diversi tipi di conchiglie?
#              
# Further request: Quali visualizzazioni sono richieste, dove e con che formati?
# Possibili dubbi:  Cosa dice di fare il testo quando il cliente potrebbe avere una conchiglia in regalo, ma non la ha nel carrello? (quindi non può essere stornato il suo prezzo)
#                   Non lo dice, dice solo: ' Scrivi un programma che calcola il prezzo finale del carrello, senza considerare le conchiglie che il cliente potrebbe ricevere gratuitamente.'
################################################################################################################################
################################################################################################################################



def lettura_prezzi(file_path):
    prezzi={}
    with open(file_path,'r',encoding='utf-8') as f:
        for line in f:
            conchiglia,prezzo=line.strip().split(': ')
            prezzi[conchiglia]=float(prezzo)
    return prezzi

def lettura_carrello(file_path):
    carrello={}
    with open(file_path,'r',encoding='utf-8') as f:
        for line in f:
            line=line.strip() # avevo scordato a lezione
            if line in carrello:
                carrello[line]+=1
            else:
                carrello[line]=1
                
    return carrello

def calcolo_conto(prezzi, carrello):
    totale=0
    for conchiglia in carrello:
        totale+=prezzi[conchiglia]*carrello[conchiglia]
    return totale

def is_applicabile(condizioni_d,carrello):
    for chiave in carrello:
        if condizioni_d[chiave]>carrello[chiave]: 
            #cosa succede se chiave non è in offerta?# Qui è sbagliato darebbe key error
            # Non è for chiave in carrello, ma for chiave in condizioni_d
            # e comunque va controllato se c'1 nel carrello altrimenti di nuovo key error.
            # versione più pulita:
            #for conchiglia, occorrenza in condizioni_d(items):
            #    if carrello_temp[conchiglia]< quantitià:
            #        flag= False
            #flag= True
            flag=False

        else:
            flag=True
#
    return flag

#main
prezzi=lettura_prezzi('prices.dat')
carrello=lettura_carrello('cart.dat')
carrello_temp=dict(carrello)

with open('offers.dat', 'r',encoding='utf-8') as f:
    for linea in f:
        linea=linea.strip() # avevo dimenticato
        condizioni,regalo=linea.strip().split(': ')
        condizioni=condizioni.split()
        condizioni_d={}
        for condizione in condizioni:
            if condizione in condizioni_d:
                condizioni_d[condizione]+=1
            else:
                condizioni_d[condizione]=1
        flag=True
        while flag: # non ha senso un flag true, while flag if flag, come si poteva fare? while is applicable per esempio
            flag=is_applicabile(condizioni_d,carrello_temp,regalo)
            if flag:
                carrello[regalo]-=1
                carrello_temp[regalo]-=1 # e se il regalo non è nel carrello????
                for chiave in condizioni_d:
                    carrello_temp[chiave]=carrello_temp[chiave]-condizioni_d[chiave] 
                # e se ci fossero conchiglie diverse nell'offerta?
                # for conchiglia, occorrenza in condizioni_d.items():
                #crrello_temp[c]-= n
                print(f'Acquistado {linea}')
                # meglio print(f'Acquistado {", ".join(condizioni)}; hai ricevuto {regalo} in regalo')


conto=calcolo_conto(prezzi,carrello)
print(f'Prezzo finale:{conto:0.2f} EUR')