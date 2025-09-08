def es_palindromo(numero: int) -> bool:
    centena = numero // 100      
    unidad = numero % 10         
    return centena == unidad      

def clasificar_regalo(id: int) -> str:
    if es_palindromo(id):
        if id % 2 == 0:
            return "boy"          
        else:
            return "girl"         
    else:
        if id % 2 == 0:
            return "man"          
        else:
            return "woman"     

print(clasificar_regalo(242))
