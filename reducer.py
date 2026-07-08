import glob

accesos = {}

for archivo in glob.glob("splits/*.out"):

    with open(archivo, "r", encoding="utf-8") as f:

        for linea in f:

            usuario, fecha_hora = linea.strip().split("\t")

            if usuario not in accesos:
                accesos[usuario] = []

            accesos[usuario].append(fecha_hora)

for usuario in sorted(accesos):

    print(f"\n{usuario} accedió fuera del horario laboral {len(accesos[usuario])} veces:")

    for fecha in accesos[usuario]:
        print(f"   - {fecha}")