"""
Funciones auxiliares para el Proyecto Integrador - Módulo 1
Contiene funciones generales, funciones de programación funcional y recursivas
"""

def suma_personalizada(a, b):
    """Función simple que suma dos números"""
    return a + b


def calcular_estadisticas(numeros):
    """Calcula estadísticas básicas de una lista de números"""
    if not numeros:
        return None
    
    return {
        "suma": sum(numeros),
        "promedio": sum(numeros) / len(numeros),
        "minimo": min(numeros),
        "maximo": max(numeros),
        "cantidad": len(numeros)
    }


def filtrar_pares(lista):
    """Filtra números pares de una lista usando filter"""
    return list(filter(lambda x: x % 2 == 0, lista))


def elevar_al_cuadrado(lista):
    """Eleva al cuadrado cada elemento usando map"""
    return list(map(lambda x: x ** 2, lista))


def factorial_recursivo(n):
    """Calcula el factorial de un número de forma recursiva"""
    if n <= 1:
        return 1
    return n * factorial_recursivo(n - 1)
