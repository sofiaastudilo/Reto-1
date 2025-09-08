def calcular_BMI(peso_lb: float, altura_inch: float) -> float:
    peso_kg = peso_lb * 0.45
    altura_m = altura_inch * 0.025
    bmi = peso_kg / (altura_m * altura_m)
    return round(bmi, 2)

print(calcular_BMI(150, 65))
