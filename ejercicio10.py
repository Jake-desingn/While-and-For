contraseña_correcta = "secreto123"
contraseña = ""

while contraseña != contraseña_correcta:
    contraseña = input("Ingresa la contraseña: ")
    if contraseña != contraseña_correcta:
        print("Contraseña incorrecta. Inténtalo de nuevo.")

print("¡Contraseña correcta! Acceso concedido.")