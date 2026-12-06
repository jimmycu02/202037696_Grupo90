"""Validacion de frecuencia en inversores solares."""

import timeit

FRECUENCIA_MINIMA = 59.5
FRECUENCIA_MAXIMA = 60.5


def validar_frecuencia_red(frecuencias_nodo, indice=0):
    """Valida las lecturas mediante un ciclo iterativo."""
    for posicion in range(indice, len(frecuencias_nodo)):
        frecuencia_actual = frecuencias_nodo[posicion]

        if not FRECUENCIA_MINIMA <= frecuencia_actual <= FRECUENCIA_MAXIMA:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")

    return True


def main():
    """Comprueba el rendimiento y las alertas."""
    historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4] * 800

    tiempo = min(timeit.repeat(
        lambda: validar_frecuencia_red(historial_freq, 0),
        number=100,
        repeat=5
    )) / 100

    print("CONTROL DE FRECUENCIA EN INVERSORES SOLARES")
    print(f"Lecturas procesadas: {len(historial_freq)}")
    print(f"Tiempo optimizado: {tiempo * 1000:.6f} ms")

    print("\nPRUEBA DE ALERTAS")
    validar_frecuencia_red([59.2, 59.5, 60.0, 60.5, 60.8])

    print("\nProceso finalizado.")


if __name__ == "__main__":
    main()
