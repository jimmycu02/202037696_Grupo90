"""Programa principal de monitoreo y control industrial."""

import control_caudal
import control_frecuencia
import datos_hardware


def mostrar_menu():
    """Presenta las opciones del sistema integrado."""
    print("\n======================================")
    print(" SISTEMA DE MONITOREO INDUSTRIAL")
    print("======================================")
    print("1. Control de caudal")
    print("2. Consulta de datos SDM630")
    print("3. Control de frecuencia")
    print("4. Salir")
    print("======================================")


def main():
    """Integra los modulos de las tareas 2, 3 y 4."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            control_caudal.main()

        elif opcion == "2":
            datos_hardware.main()

        elif opcion == "3":
            control_frecuencia.main()

        elif opcion == "4":
            print("Sistema finalizado correctamente.")
            break

        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    main()
