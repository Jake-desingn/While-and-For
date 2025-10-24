n = int(input("Ingresa un número entero positivo: "))
contador = 0
temp = n

if temp == 0:
    contador = 1
else:
    while temp > 0:
        contador += 1
        temp //= 10

print(f"El número {n} tiene {contador} dígito(s).")