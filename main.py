import sys
import conocimiento as kb
from motor import mejor_ruta, explicar


def main():
    if len(sys.argv) == 3:
        a, b = sys.argv[1], sys.argv[2]
    else:
        print("Estaciones:", ", ".join(sorted(kb.ESTACIONES)))
        a = input("Origen (A): ").strip()
        b = input("Destino (B): ").strip()
    try:
        print(explicar(mejor_ruta(a, b)))
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
