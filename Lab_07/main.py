def leggi_file (nome_file,output_file):
    parole= []
    words = []
    with open (output_file, 'w', encoding='utf-8') as f:
        with open (nome_file, 'r', encoding='utf-8') as o:
            for riga in f:
                parola=riga.split()
                parole.append(parola)
                print(parole, file=output_file)
            for line in o:
                word = line.split("'")[-1]
                words.append(word)
    return words

parole = leggi_file('input.txt', 'output_txt')
print (parole)
