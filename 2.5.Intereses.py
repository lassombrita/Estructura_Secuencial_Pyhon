# 2.5.Intereses - Interés simple

capital = float(input("Ingrese el capital inicial: "))
tasa = float(input("Ingrese la tasa de interés (%): "))
tiempo = float(input("Ingrese el tiempo en años: "))
interes = capital * tasa / 100 * tiempo
print("El interés simple es:", interes)
