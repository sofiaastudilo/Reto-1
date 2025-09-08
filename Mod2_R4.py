def conteo_de_materias(nombre_materia_1, nombre_materia_2, nombre_materia_3):
    favoritas = ["programacion", "matematica", "filosofia", "literatura"]
    contador = 0
    
    for palabra in favoritas:
        if palabra in nombre_materia_1:
            contador += 1
            break  
    
    for palabra in favoritas:
        if palabra in nombre_materia_2:
            contador += 1
            break
    
    for palabra in favoritas:
        if palabra in nombre_materia_3:
            contador += 1
            break
    
    return contador

print(conteo_de_materias("programacion avanzada", "historia", 
                         "literatura universal"))
