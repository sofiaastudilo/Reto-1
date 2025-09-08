def picas_y_fijas(numero_secreto, intento):

    secreto = str(numero_secreto)
    intento = str(intento)
    
    picas = 0
    fijas = 0
    
    for i in range(4):
        if intento[i] == secreto[i]:
            fijas += 1
        elif intento[i] in secreto:
            picas += 1
    
    return {"picas": picas, "fijas": fijas}

print(picas_y_fijas(1234, 1325))
