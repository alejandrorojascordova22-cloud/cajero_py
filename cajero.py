import psycopg2

DB_URL = "postgresql://neondb_owner:npg_Si4zPr2WkAfs@ep-lingering-glitter-adsa56dl-pooler.c-2.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


def crear_usuario():
    nombre = input("Nuevo nombre de usuario: ")
    contrasena = input("Contraseña: ")
    saldo = float(input("Saldo inicial: "))
    conn = psycopg2.connect(DB_URL)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO usuarios (nombre, contraseña, saldo) VALUES (%s, %s, %s)", (nombre, contrasena, saldo))
        conn.commit()
        print("Usuario creado exitosamente.")
    except psycopg2.errors.UniqueViolation:
        conn.rollback()
        print("Ese nombre de usuario ya existe.")
    except Exception as e:
        conn.rollback()
        print(f"Error: {e}")
    finally:
        cursor.close()
        conn.close()


def login():
    usuario = input("Usuario: ")
    contrasena = input("Contraseña: ")
    conn = psycopg2.connect(DB_URL)
    cursor = conn.cursor()
    cursor.execute("SELECT saldo FROM usuarios WHERE nombre = %s AND contraseña = %s", (usuario, contrasena))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        print(f"Acceso concedido. Bienvenido, {usuario}.")
        return usuario, resultado[0]
    else:
        print("Accesos no válidos.")
        return None, None


def es_despachable(cantidad):
    billetes = [500, 200, 100, 50]
    for b in billetes:
        if cantidad % b == 0:
            return True
    return False if cantidad < 50 else cantidad % 50 != 0 and cantidad % 100 != 0 and cantidad % 200 != 0 and cantidad % 500 != 0


def menu(usuario, saldo):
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
                saldo -= cantidad
                conn = psycopg2.connect(DB_URL)
                cursor = conn.cursor()
                cursor.execute("UPDATE usuarios SET saldo = %s WHERE nombre = %s", (saldo, usuario))
                conn.commit()
                cursor.close()
                conn.close()
                print(f"Se despacharon ${cantidad}.")
        elif opcion == "2":
            cantidad = int(input("Cantidad a cargar: "))
            if cantidad < 50:
                print("Solo puedes cargar desde $50.")
            elif cantidad % 50 != 0:
                print("Solo puedes cargar en billetes de $50, $100, $200 y $500.")
            else:
                saldo += cantidad
                conn = psycopg2.connect(DB_URL)
                cursor = conn.cursor()
                cursor.execute("UPDATE usuarios SET saldo = %s WHERE nombre = %s", (saldo, usuario))
                conn.commit()
                cursor.close()
                conn.close()
                print(f"Se cargaron ${cantidad}.")
        elif opcion == "3":
            print("Gracias por usar el cajero. ¡Hasta luego!")
            break
        else:
            print("Opción no válida.")


def main():
    while True:
        print("1. Crear nuevo usuario")
        print("2. Iniciar sesión")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            usuario, saldo = login()
            if usuario:
                menu(usuario, saldo)
        elif opcion == "3":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()