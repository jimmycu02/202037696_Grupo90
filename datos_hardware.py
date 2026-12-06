"""Consulta de registros del analizador SDM630."""

# Registros y umbrales del ejercicio academico.
power_sdm = {
    "0x00": {
        "register_name": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
        "unit": "V",
    },
    "0x06": {
        "register_name": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
        "unit": "A",
    },
    "0x46": {
        "register_name": "Frecuencia de red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
        "unit": "Hz",
    },
}


def consultar_registro(consulta):
    """Busca un registro por direccion o nombre."""
    consulta = consulta.strip().lower()
    registro = power_sdm.get(consulta)

    if registro is not None:
        return registro

    for datos in power_sdm.values():
        nombre = datos.get("register_name", "")
        if nombre.lower() == consulta:
            return datos

    return None


def main():
    """Realiza un maximo de cinco consultas."""
    print("ANALIZADOR DE REDES SDM630")

    for intento in range(5):
        consulta = input(
            "\nIngrese direccion, nombre o salir: "
        )

        if consulta.strip().lower() == "salir":
            break

        registro = consultar_registro(consulta)

        if registro is None:
            print("Registro no encontrado.")
        else:
            for clave, valor in registro.items():
                print(f"{clave}: {valor}")

    print("Consulta finalizada.")


if __name__ == "__main__":
    main()
