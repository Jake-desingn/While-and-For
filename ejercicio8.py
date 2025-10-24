n = int(input("Ingresa el número de términos de la serie de Fibonacci: "))

if n <= 0:
    print("Por favor ingresa un número positivo.")
elif n == 1:
    print("0")
else:
    a, b = 0, 1
    print(a)
    print(b)
    for _ in range(2, n):
        c = a + b
        print(c)
        a, b = b, c