elements = ["poma", "pera", "taronja", "platan"]
seleccio = None

try:
    pos = int(input("Escriu una posicio (0-3): "))
    assert 0 <= pos <= 3, "La posicio te que estar entre 0 i 3."
    seleccio = elements[pos]
    print(f"El element de la posicio {pos} es: {seleccio}")
except ValueError:
    print("Tens que introduir un numero enter")
except AssertionError as e:
    print(e)
finally:
    print("Comprovacio finalitzada.")
    print(f"Longitud de la llista: {len(elements)}")
    seleccio = None
    print(f"Seleccio reiniciada a: {seleccio}")