
def leggi_intercettazione(nome_file):

    with open(nome_file, 'r', encoding='utf-8') as f:

        lista_righe = []
        for line in f:
            lista_righe.append(line.rstrip())

    #print(lista_righe)
    return lista_righe

def censura(l_righe):

    lista_indici_vietati = []
    for i in range(len(l_righe)):
        if "bob" in l_righe[i] or "arctor" in l_righe[i]:
            lista_indici_vietati.append(i-1)
            lista_indici_vietati.append(i-2)
            lista_indici_vietati.append(i)
            lista_indici_vietati.append(i+1)
            lista_indici_vietati.append(i+2)

    lista_righe_censurato = []

    for i in range(len(l_righe)):
        if i not in lista_indici_vietati:
            lista_righe_censurato.append(l_righe[i])

    #print(lista_righe_censurato)
    return lista_righe_censurato

def file_output(l_censurato, nome_file):

    with open(nome_file, 'w', encoding='utf-8') as outf:

            for righe in l_censurato:
                outf.writelines(righe + "\n")

def calcola_distanza(lista_righe):
    lista_polizia = []
    lista_parole = []

    for i in range(len(lista_righe)):
        if "bob" in lista_righe[i] or "arctor" in lista_righe[i]:
            lista_parole.append(i)
        if "polizia" in lista_righe[i]:
            lista_polizia.append(i)

    #print(lista_polizia, lista_parole)

    first = True
    for i in lista_polizia:
        for j in lista_parole:
            distanza = abs(i - j)
            if first:
                min = distanza
                first = False
            if distanza < min:
                min = distanza
    if first:
        print("la parola polizia non è mai stata pronunciata insieme al nome")
    else:
        print(f"La parola polizia è stata pronunciata a {min} righe di distanza dal nome ")


def main():
    lista_righe = leggi_intercettazione("intercettazione.txt")
    lista_righe_censurato = censura(lista_righe)
    file_output(lista_righe_censurato, 'censurato.txt')
    calcola_distanza(lista_righe)
main()
