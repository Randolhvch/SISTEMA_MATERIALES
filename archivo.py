# Versión 5: Sistema Avanzado con Resinas Especiales
print("---------------------------------------------------------")
print("+++++++++++++++ 3D SERVICES S.A. +++++++++++++++")
print("---------------------------------------------------------")

volumen = float(input("Ingrese el volumen de la pieza (ml): "))

# Condición Principal
if volumen <= 500:
    costo_ml = float(input("Ingrese el costo base de la resina por ml ($): "))
    costo_base = volumen * costo_ml

    print("\nTipos de Resina disponibles:")
    print("1. Estándar (Sin recargo)")
    print("2. Premium (Alta resistencia, +25% de recargo)")
    tipo_resina = int(input("Seleccione el tipo de resina (1 o 2): "))
    
    # Condición Anidada (Dentro del bloque válido)
    if tipo_resina == 2:
        costo_final = costo_base * 1.25
        print("\n-> Resina Premium seleccionada. Se aplicó recargo.")
    else:
        costo_final = costo_base
        print("\n-> Resina Estándar seleccionada.")
    print(f"Estado: ¡Aprobado para impresión!")
    print(f"El costo total final será: ${costo_final:.2f}")
else:
    print("¡Error! La pieza excede la capacidad máxima de la impresora (500 ml).")