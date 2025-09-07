def login():
    usuario = input("Usuario: ")
    contrasena = input("Contraseña: ")
    if usuario == "ale" and contrasena == "ale123":
        print("Acceso concedido. Bienvenido, ale.")
        return True
    else:
        print("Accesos no válidos.")
        return False


def es_despachable(cantidad):
    billetes = [500, 200, 100, 50]
    for b in billetes:
        if cantidad % b == 0:
            return True
    return False if cantidad < 50 else cantidad % 50 != 0 and cantidad % 100 != 0 and cantidad % 200 != 0 and cantidad % 500 != 0


def menu():
    saldo = 18500
    while True:
        print(f"\nSaldo actual: ${saldo}")
        print("1. Retirar dinero")
        print("2. Cargar dinero")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            cantidad = int(input("Cantidad a retirar: "))
            if cantidad > saldo:
                print("No tienes suficiente saldo.")
            elif cantidad < 50:
                print("Solo puedes retirar desde $50.")
            elif cantidad % 50 != 0:
                print("Solo puedes retirar en billetes de $50, $100, $200 y $500.")
            else:
                print(f"Se despacharon ${cantidad}.")
                saldo -= cantidad
        elif opcion == "2":
            cantidad = int(input("Cantidad a cargar: "))
            if cantidad < 50:
                print("Solo puedes cargar desde $50.")
            elif cantidad % 50 != 0:
                print("Solo puedes cargar en billetes de $50, $100, $200 y $500.")
            else:
                print(f"Se cargaron ${cantidad}.")
                saldo += cantidad
        elif opcion == "3":
            print("Gracias por usar el cajero. ¡Hasta luego!")
            break
        else:
            print("Opción no válida.")


def main():
    if login():
        menu()


if __name__ == "__main__":
    main()