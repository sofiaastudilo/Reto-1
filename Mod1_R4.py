def calcular_horario_llegada(hora_salida: int, minuto_salida: int, segundo_salida: int,
 duracion_horas: int, duracion_minutos: int, duracion_segundos: int) -> str:
    
    segundos = segundo_salida + duracion_segundos
    minutos = minuto_salida + duracion_minutos + (segundos // 60)
    horas = hora_salida + duracion_horas + (minutos // 60)

    segundos = segundos % 60
    minutos = minutos % 60
    horas = horas % 24  

    return str(horas) + ":" + str(minutos) + ":" + str(segundos)

print(calcular_horario_llegada(14, 30, 45, 2, 40, 30))
