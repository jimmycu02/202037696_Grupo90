"""Control de caudal en un proceso de destilacion."""

CAUDAL_MINIMO = 12
CAUDAL_MAXIMO = 18
LIMITE_TURBULENCIA = 25
MAX_CICLOS = 50


def controlar_caudal(caudal):
    """Simula el control automatico del caudal."""
    print("SISTEMA DE CONTROL DE CAUDAL")

    for ciclo in range(MAX_CICLOS):
        print(f"\nCiclo {ciclo + 1}")
        print(f"Caudal actual: {caudal:.2f}")

        if caudal > LIMITE_TURBULENCIA:
            print("ALERTA: Lote descartado por turbulencia")
            break

        if caudal < CAUDAL_MINIMO:
            print("Abriendo electrovalvula de entrada")
            caudal += 1.5

        elif CAUDAL_MINIMO <= caudal <= CAUDAL_MAXIMO:
            print("Caudal de destilacion en zona optima")
            caudal += 0.1

        else:
            print("Cerrando compuerta por exceso de flujo")
            caudal -= 2.0

    print("\nProceso finalizado.")
    return caudal


def main():
    """Ejecuta la simulacion de control."""
    try:
        caudal_inicial = float(input("Ingrese caudal inicial: "))

        if caudal_inicial < 0:
            print("Error: El caudal no puede ser negativo.")
        else:
            controlar_caudal(caudal_inicial)

    except ValueError:
        print("Error: Ingrese un valor numerico.")


if __name__ == "__main__":
    main()
