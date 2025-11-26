contador = 0
numero = int(input("Escriu un numero (0 per a acabar): "))
while numero != 0:
    if numero > 0:
        contador = contador + 1
    numero = int(input("Escriu un numero (0 per a acabar): "))
print("Has escrit", contador, "numeros positius.")