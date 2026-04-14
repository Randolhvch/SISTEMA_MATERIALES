# Versión 4: Clasificador Múltiple
print("---------------------------------------------------------")
print("+++++++++++++++ 3D SERVICES S.A. +++++++++++++++")
print("---------------------------------------------------------")

volumen = float(input("Ingrese el volumen de la pieza (ml): "))

if volumen > 500:
    print("Categoría: RECHAZADA. Excede la capacidad (500 ml).")
elif volumen > 300:
    print("Categoría: PIEZA GRANDE. Tiempo de impresión estimado: Alto.")
elif volumen > 100:
    print("Categoría: PIEZA MEDIANA. Tiempo de impresión estimado: Medio.")
else:
    print("Categoría: PIEZA PEQUEÑA. Tiempo de impresión estimado: Bajo.")
if volumen <= 500:
    costo_ml = float(input("\nIngrese el costo de la resina por ml ($): "))
    costo_total = volumen * costo_ml
    print(f"El costo total será: ${costo_total:.2f}")