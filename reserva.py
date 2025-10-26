class SistemaReserva:
    """
    Clase que representa un sistema básico de reservas.

    Este sistema permite realizar, listar y cancelar reservas para distintos espacios,
    garantizando que no existan conflictos de horario. Las reservas se almacenan en 
    memoria en una lista de diccionarios.
    """

    def __init__(self):
        """
        Inicializa el sistema de reservas.

        Atributos:
        ----------
        reservas : list
            Lista que almacena todas las reservas. 
            Cada reserva es un diccionario con las claves 'espacio' y 'fecha_hora'.
        """
        self.reservas = []  # Lista para almacenar las reservas

    def buscar_disponibilidad(self, espacio, fecha_hora):
        """
        Verifica si un espacio está disponible en una fecha y hora dadas.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio que se desea reservar.
        fecha_hora : str
            Fecha y hora de la reserva (por ejemplo: '2025-10-25 10:00').

        Retorna:
        --------
        bool
            True si el espacio está disponible, False si ya existe una reserva para ese horario.
        """
        # Se recorre la lista de reservas existentes
        for reserva in self.reservas:
            # Si el espacio y la fecha/hora coinciden, no está disponible
            if reserva['espacio'] == espacio and reserva['fecha_hora'] == fecha_hora:
                return False
        return True  # Si no se encontró coincidencia, está disponible

    def realizar_reserva(self, espacio, fecha_hora):
        """
        Realiza una nueva reserva si el espacio está disponible.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio a reservar.
        fecha_hora : str
            Fecha y hora en la que se desea realizar la reserva.

        Retorna:
        --------
        str
            Mensaje indicando el resultado de la operación: si la reserva fue exitosa
            o si hubo un conflicto con una reserva existente.
        """
        # Verificar disponibilidad antes de agregar la reserva
        if not self.buscar_disponibilidad(espacio, fecha_hora):
            return "El espacio no está disponible en la fecha y hora seleccionadas."

        # Se agrega la nueva reserva al listado
        self.reservas.append({'espacio': espacio, 'fecha_hora': fecha_hora})
        return "Reserva realizada con éxito."

    def listar_reservas(self):
        """
        Devuelve la lista actual de reservas realizadas.

        Retorna:
        --------
        list
            Lista de diccionarios que contienen los datos de las reservas.
        """
        return self.reservas

    def cancelar_reserva(self, espacio, fecha_hora):
        """
        Cancela una reserva existente si coincide el espacio y la fecha/hora.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio reservado.
        fecha_hora : str
            Fecha y hora de la reserva a cancelar.

        Retorna:
        --------
        str
            Mensaje indicando si la cancelación fue exitosa o si no se encontró la reserva.
        """
        # Se crea una copia temporal de la lista para evitar errores al eliminar durante la iteración
        for reserva in list(self.reservas):
            if reserva['espacio'] == espacio and reserva['fecha_hora'] == fecha_hora:
                self.reservas.remove(reserva)
                return "Reserva cancelada con éxito."
        return "No se encontró la reserva para cancelar."
