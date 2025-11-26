import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='operacions.log',
    filemode='w'
)

logging.info("Programa iniciat")

num1 = float(input("Escriu el primer numero: "))
num2 = float(input("Escriu el segon numero: "))

resultat = num1 + num2
logging.info(f"Suma: {num1} + {num2} = {resultat}")
print(f"Suma: {resultat}")

resultat = num1 - num2
logging.info(f"Resta: {num1} - {num2} = {resultat}")
print(f"Resta: {resultat}")

resultat = num1 * num2
logging.info(f"Multiplicacio: {num1} * {num2} = {resultat}")
print(f"Multiplicacio: {resultat}")

try:
    resultat = num1 / num2
    logging.info(f"Divisio: {num1} / {num2} = {resultat}")
    print(f"Divisio: {resultat}")
except ZeroDivisionError:
    logging.error(f"No pots dividir {num1} per zero")
    print("Error: No es pot dividir per zero")

logging.info("Programa finalitzat")