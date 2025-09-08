def calcular_cambio(cambio: int) -> str:
    m500 = cambio // 500
    cambio %= 500
    
    m200 = cambio // 200
    cambio %= 200
    
    m100 = cambio // 100
    cambio %= 100
    
    m50 = cambio // 50
    
    return str(m500) + "," + str(m200) + "," + str(m100) + "," + str(m50)

print(calcular_cambio(1350))
