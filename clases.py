
class Actividad:
    """
    Clase que modela una actividad financiera.
    
    Atributos:
        nombre (str): Nombre de la actividad
        tipo (str): Tipo de actividad
        presupuesto (float): Presupuesto asignado
        gasto_real (float): Gasto real ejecutado
    """
    
    def __init__(self, nombre, tipo, presupuesto, gasto_real):
        """
        Constructor de la clase Actividad.
        
        Args:
            nombre (str): Nombre de la actividad
            tipo (str): Tipo de actividad
            presupuesto (float): Presupuesto asignado
            gasto_real (float): Gasto real
        """
        self.nombre = nombre
        self.tipo = tipo
        self.presupuesto = presupuesto
        self.gasto_real = gasto_real
    
    def esta_en_presupuesto(self):
        """
        Verifica si el gasto real está dentro del presupuesto.
        
        Returns:
            bool: True si está dentro del presupuesto, False en caso contrario
        """
        return self.gasto_real <= self.presupuesto
    
    def mostrar_info(self):
        """
        Devuelve un resumen de la información de la actividad.
        
        Returns:
            str: Resumen formateado de la actividad
        """
        diferencia = self.presupuesto - self.gasto_real
        estado = "Dentro del presupuesto" if self.esta_en_presupuesto() else "Presupuesto excedido"
        
        info = f"""
        Actividad: {self.nombre}
        Tipo: {self.tipo}
        Presupuesto: ${self.presupuesto:,.2f}
        Gasto Real: ${self.gasto_real:,.2f}
        Diferencia: ${abs(diferencia):,.2f}
        Estado: {estado}
        """
        return info
    
    def calcular_diferencia(self):
        """
        Calcula la diferencia entre presupuesto y gasto real.
        
        Returns:
            float: Diferencia (positiva si hay saldo, negativa si hay excedente)
        """
        return self.presupuesto - self.gasto_real
    
    def calcular_porcentaje_uso(self):
        """
        Calcula el porcentaje de uso del presupuesto.
        
        Returns:
            float: Porcentaje de uso (0-100+)
        """
        if self.presupuesto > 0:
            return (self.gasto_real / self.presupuesto) * 100
        return 0
    
    def __str__(self):
        """
        Representación en string del objeto.
        
        Returns:
            str: Descripción breve de la actividad
        """
        return f"Actividad({self.nombre}, {self.tipo}, ${self.presupuesto:.2f})"
    
    def __repr__(self):
        """
        Representación para desarrollo del objeto.
        
        Returns:
            str: Representación completa de la actividad
        """
        return f"Actividad(nombre='{self.nombre}', tipo='{self.tipo}', presupuesto={self.presupuesto}, gasto_real={self.gasto_real})"


class Estudiante:
    """Clase que representa un estudiante con sus calificaciones"""
    
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = []
    
    def agregar_calificacion(self, materia, nota):
        """Agrega una calificación del estudiante"""
        self.calificaciones.append({"materia": materia, "nota": nota})
    
    def calcular_promedio(self):
        """Calcula el promedio de calificaciones"""
        if not self.calificaciones:
            return 0
        return sum(c["nota"] for c in self.calificaciones) / len(self.calificaciones)
    
    def obtener_estado(self):
        """Determina si el estudiante aprobó o reprobó"""
        promedio = self.calcular_promedio()
        if promedio >= 6.0:
            return "Aprobado"
        else:
            return "Reprobado"
    
    def __str__(self):
        return f"Estudiante: {self.nombre}, Edad: {self.edad}, Promedio: {self.calcular_promedio():.2f}"


class CuentaBancaria:
    """Clase que simula una cuenta bancaria"""
    
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial
        self.historial = []
    
    def depositar(self, monto):
        """Deposita dinero en la cuenta"""
        if monto > 0:
            self.__saldo += monto
            self.historial.append(f"Depósito: +${monto:.2f}")
            return True
        return False
    
    def retirar(self, monto):
        """Retira dinero de la cuenta"""
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto
            self.historial.append(f"Retiro: -${monto:.2f}")
            return True
        return False
    
    def consultar_saldo(self):
        """Consulta el saldo actual"""
        return self.__saldo
    
    def obtener_historial(self):
        """Obtiene el historial de transacciones"""
        return self.historial.copy()
