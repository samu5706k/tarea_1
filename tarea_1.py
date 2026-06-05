saldo = 5.00
precio_papas     = 1.50
precio_chocolate = 2.00
precio_refresco  = 2.50

compras_papas     = 0
compras_chocolate = 0
compras_refresco  = 0
total_compras     = 0
print(" Bienvenido a la máquina de snacks.")
print("   Saldo inicial: Bs. " + str(saldo))
continuar = True
while continuar:
    print("      MÁQUINA DE SNACKS       ")
    print("  1. Papas         Bs. 1.50   ")
    print("  2. Chocolate     Bs. 2.00   ")
    print("  3. Refresco      Bs. 2.50   ")
    print("  Saldo: Bs. " + str(round(saldo, 2)) + "           ")
    print("  0. Salir                    ")
    opcion = input("Selecciona una opción: ")
    if opcion == "1":
        if saldo >= precio_papas:
            saldo = saldo - precio_papas
            compras_papas = compras_papas + 1
            total_compras = total_compras + 1
            print(" Compraste: Papas  |  Saldo restante: Bs. " + str(round(saldo, 2)))
        else:
            print(" Saldo insuficiente para Papas (Bs. 1.50)")
    elif opcion == "2":
        if saldo >= precio_chocolate:
            saldo = saldo - precio_chocolate
            compras_chocolate = compras_chocolate + 1
            total_compras = total_compras + 1
            print(" Compraste: Chocolate  |  Saldo restante: Bs. " + str(round(saldo, 2)))
        else:
            print("Saldo insuficiente para Chocolate (Bs. 2.00)")

    elif opcion == "3":
        if saldo >= precio_refresco:
            saldo = saldo - precio_refresco
            compras_refresco = compras_refresco + 1
            total_compras = total_compras + 1
            print(" Compraste: Refresco  |  Saldo restante: Bs. " + str(round(saldo, 2)))
        else:
            print(" Saldo insuficiente para Refresco (Bs. 2.50)")
    elif opcion == "0":
        print("Hasta luego")
        continuar = False
    else:
        print(" Opción inválida. Intenta de nuevo.")

    if saldo == 0 and continuar:
        print("\n  Sin saldo. Sesión terminada.")
        continuar = False
print("         RESUMEN FINAL        ")
if total_compras == 0:
    print(" No realizaste ninguna       ")
    print(" compra.                     ")
else:
    print("  Total de productos: " + str(total_compras) + "       ")
    if compras_papas > 0:
        print("  • Papas:      " + str(compras_papas) + " unidad(es)    ")
    if compras_chocolate > 0:
        print("  • Chocolate:  " + str(compras_chocolate) + " unidad(es)    ")
    if compras_refresco > 0:
        print("  • Refresco:   " + str(compras_refresco) + " unidad(es)    ")
    print("  Saldo restante: Bs. " + str(round(saldo, 2)) + "       ")