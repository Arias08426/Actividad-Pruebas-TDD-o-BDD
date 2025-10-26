import unittest
from reserva import SistemaReserva


class SistemaReserva:
    """
    Clase que gestiona un sistema básico de reservas para espacios.

    Permite realizar, listar y cancelar reservas, validando la disponibilidad 
    de un espacio en una fecha y hora específicas. Las reservas se almacenan 
    en memoria dentro de una lista.
    """

    def __init__(self):
        """
        Inicializa el sistema de reservas.

        Atributos:
        ----------
        reservas : list
            Lista que contiene los registros de reservas. 
            Cada reserva es un diccionario con las claves 'espacio' y 'fecha_hora'.
        """
        self.reservas = []

    def buscar_disponibilidad(self, espacio, fecha_hora):
        """
        Verifica si un espacio está disponible para una fecha y hora dadas.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio a reservar.
        fecha_hora : str
            Fecha y hora solicitada para la reserva (en formato 'YYYY-MM-DD HH:MM').

        Retorna:
        --------
        bool
            True si el espacio está disponible, False si ya está reservado.
        """
        for reserva in self.reservas:
            if reserva['espacio'] == espacio and reserva['fecha_hora'] == fecha_hora:
                return False  # Ya hay una reserva en esa fecha y hora
        return True  # El espacio está libre

    def realizar_reserva(self, espacio, fecha_hora):
        """
        Realiza una reserva para un espacio en una fecha y hora específicas.

        Primero valida que el espacio esté disponible antes de añadir la reserva.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio a reservar.
        fecha_hora : str
            Fecha y hora de la reserva.

        Retorna:
        --------
        str
            Mensaje indicando si la reserva fue realizada o si hubo conflicto.
        """
        if not self.buscar_disponibilidad(espacio, fecha_hora):
            return "El espacio no está disponible en la fecha y hora seleccionadas."
        self.reservas.append({'espacio': espacio, 'fecha_hora': fecha_hora})
        return "Reserva realizada con éxito."

    def listar_reservas(self):
        """
        Devuelve la lista completa de reservas realizadas.

        Retorna:
        --------
        list
            Lista de diccionarios con los datos de las reservas actuales.
        """
        return self.reservas

    def cancelar_reserva(self, espacio, fecha_hora):
        """
        Cancela una reserva existente si coincide con el espacio y la fecha/hora indicados.

        Parámetros:
        -----------
        espacio : str
            Nombre o identificador del espacio reservado.
        fecha_hora : str
            Fecha y hora de la reserva a cancelar.

        Retorna:
        --------
        str
            Mensaje indicando si la reserva fue cancelada o no se encontró.
        """
        # Se usa list() para evitar errores si se modifica la lista durante la iteración
        for reserva in list(self.reservas):
            if reserva['espacio'] == espacio and reserva['fecha_hora'] == fecha_hora:
                self.reservas.remove(reserva)
                return "Reserva cancelada con éxito."
        return "No se encontró la reserva para cancelar."
