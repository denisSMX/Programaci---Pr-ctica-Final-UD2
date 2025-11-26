elements = ["poma", "pera", "taronja", "platan"]

try:
    posicio = int(input("Escriu una posicio (0-3): "))
    print(f"El element a la posicio {posicio} es: {elements[posicio]}")
except ValueError:
    print("Tens que escriure un numero enter")
except IndexError:
    print("Esta posicio no existeix")
finally:
    print("Intent completat.")