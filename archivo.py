# Versión 3: Validador de Impresión 3D V2
print("---------------------------------------------------------")
print("+++++++++++++++ 3D SERVICES S.A. +++++++++++++++")
print("++++++ SISTEMA DE CÁLCULO DE MATERIALES ++++++")
print("---------------------------------------------------------")

capacidad_maxima = 500.0
volumen = float(input("Ingrese el volumen de la pieza (ml): "))
if volumen > capacidad_maxima:
    print("¡Error! La pieza excede la capacidad máxima de la impresora (500 ml).")
    print("Sugerencia: Divida el modelo en partes más pequeñas.")
else:
    costo_ml = float(input("Ingrese el costo de la resina por ml ($): "))
    costo_total = volumen * costo_ml
    print("\nEstado: ¡Aprobado para impresión!")
    print(f"El costo total será: ${costo_total:.2f}")