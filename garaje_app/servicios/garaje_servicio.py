class GarajeServicio:
    def __init__(self):
        # Lista privada para almacenar objetos de tipo Vehiculo
        self._vehiculos = []

    def agregar_vehiculo(self, vehiculo):
        self._vehiculos.append(vehiculo)

    def obtener_todos(self):
        return self._vehiculos