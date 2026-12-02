def prepara_tela (altezza,larghezza):
    tela = dict()

    for i in range (altezza):
        for j in range(larghezza):
            tela[(i,j)] = 9

    return tela, altezza, larghezza

def visualizza_tela (tela, altezza, larghezza):
    for i in range(altezza):
        for j in range(larghezza):
            print (tela[(i,j)], end=" ")
        print()

def leggi_istruzioni (path_file_input):
    istruzioni = dict()
    with open(path_file_input, "r", encoding="utf-8") as f:
        righe = f.readlines()
        for riga in righe:
            riga = riga.rstrip()
            riga = riga.split()
            path_immagine = riga[0]
            pixel_iniziale_x = int(riga[1])
            pixel_iniziale_y = int(riga[2])
            istruzioni[path_immagine]=(pixel_iniziale_x, pixel_iniziale_y)

    return istruzioni

def dipingi (tela, istruzioni, altezza, larghezza):
    for istruzione in istruzioni.items():
        coordinate_inizio = istruzione[1]
        x_inizio= coordinate_inizio[0]
        y_inizio = coordinate_inizio[1]
        immagine = elabora_immagine(istruzione[0])
        for x_pixel, y_pixel in immagine.keys():
            if (x_inizio + x_pixel) < altezza and (y_inizio + y_pixel) < larghezza:
                tela[(x_inizio + x_pixel, y_inizio + y_pixel)] = immagine[(x_pixel, y_pixel)]
    return tela

def elabora_immagine(path_file_immagine):
    immagine= dict()
    with open(path_file_immagine, "r", encoding="utf-8") as f:
        pixel = f.readlines()
        for i in range(len(pixel)):
            riga = pixel[i].rstrip()
            for j in range(len(riga)):
                if riga[j] != "X":
                    immagine[(i,j)] = riga [j]
    print(immagine.keys())
    return immagine




tela, altezza, larghezza = prepara_tela(10, 10)
visualizza_tela(tela, altezza, larghezza)
istruzioni = leggi_istruzioni("input.txt")
tela= dipingi (tela, istruzioni, altezza, larghezza)
visualizza_tela (tela, altezza, larghezza)

