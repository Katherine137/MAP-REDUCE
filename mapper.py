import sys
from datetime import datetime

filename = sys.argv[1]

inicio = datetime.strptime("08:00:00", "%H:%M:%S").time()
fin = datetime.strptime("18:00:00", "%H:%M:%S").time()

accesos = {}

with open(filename, "r", encoding="utf-8") as archivo:

    for linea in archivo:

        linea = linea.strip()

        if not linea:
            continue

        try:
            partes = linea.split()

            fecha = partes[0]
            hora = partes[1]
            usuario = partes[2].split(":")[1]

            hora_actual = datetime.strptime(hora, "%H:%M:%S").time()

            if hora_actual < inicio or hora_actual > fin:
                accesos.setdefault(usuario, []).append(f"{fecha} {hora}")

        except Exception:
            continue

for usuario in sorted(accesos):

    cantidad = len(accesos[usuario])

    if cantidad == 1:
        print(f"{usuario} accedió fuera del horario laboral 1 vez:")
    else:
        print(f"{usuario} accedió fuera del horario laboral {cantidad} veces:")

    for fecha in accesos[usuario]:
        print(f"  - {fecha}")

    print()