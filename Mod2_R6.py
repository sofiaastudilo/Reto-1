def mejor_del_salon(estudiante1, estudiante2, estudiante3, estudiante4, estudiante5):
    estudiantes = [estudiante1, estudiante2, estudiante3, estudiante4, estudiante5]
    
    mejor_nombre = None
    mejor_promedio = -1
    
    for est in estudiantes:
        promedio = (est["matematicas"] + est["español"] + est["ciencias"] + est["literatura"] + est["arte"]) / 5
        
        if mejor_nombre is None or promedio > mejor_promedio or (promedio == mejor_promedio and est["nombre"].lower() < mejor_nombre.lower()):
            mejor_promedio = promedio
            mejor_nombre = est["nombre"]
    
    return mejor_nombre

print(mejor_del_salon(
    {"nombre": "Ana", "matematicas": 90, "español": 85, "ciencias": 88, "literatura": 92, "arte": 80},
    {"nombre": "Luis", "matematicas": 95, "español": 70, "ciencias": 85, "literatura": 88, "arte": 90},
    {"nombre": "Maria", "matematicas": 90, "español": 95, "ciencias": 85, "literatura": 90, "arte": 85},
    {"nombre": "Jose", "matematicas": 88, "español": 86, "ciencias": 80, "literatura": 89, "arte": 92},
    {"nombre": "Sofia", "matematicas": 92, "español": 90, "ciencias": 85, "literatura": 87, "arte": 91}
))
