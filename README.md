# Proyecto Integrador - Módulo 1

## Descripción
Aplicación interactiva desarrollada en Streamlit que integra los conceptos fundamentales de Python aprendidos en el Módulo 1.

## Estructura del Proyecto

```
Proyecto/
│
├── app.py                 # Archivo principal - Navegación y página Home
├── ejercicio1.py          # Variables y estructuras de datos
├── ejercicio2.py          # Control de flujo (condicionales y bucles)
├── ejercicio3.py          # Funciones y programación funcional
├── ejercicio4.py          # Programación Orientada a Objetos
├── clases.py              # Clases: Estudiante y CuentaBancaria
├── funciones.py           # Funciones auxiliares
└── README.md              # Este archivo
```

## Módulos

### app.py
Archivo principal que contiene:
- Configuración de la página
- Menú de navegación lateral
- Página Home con información del proyecto
- Llamadas a los ejercicios

### ejercicio1.py
Módulo de **Variables y Estructuras de Datos** que incluye:
- Tipos de variables (str, int, float, bool)
- Listas, tuplas, diccionarios y sets
- Gestor de lista interactivo

### ejercicio2.py
Módulo de **Control de Flujo** que incluye:
- Condicionales (if/elif/else)
- Bucles (for y while)
- Juego interactivo: Adivina el número
- Secuencia de Fibonacci

### ejercicio3.py
Módulo de **Funciones y Programación Funcional** que incluye:
- Funciones personalizadas
- Funciones lambda
- Map, filter
- Funciones recursivas (factorial)
- Calculadora de estadísticas

### ejercicio4.py
Módulo de **Programación Orientada a Objetos** que incluye:
- Sistema de gestión de estudiantes
- Sistema bancario simulado
- Ejemplos de encapsulamiento

### clases.py
Contiene las clases:
- `Estudiante`: Maneja calificaciones y promedio
- `CuentaBancaria`: Simula operaciones bancarias

### funciones.py
Contiene funciones auxiliares:
- `suma_personalizada()`
- `calcular_estadisticas()`
- `filtrar_pares()`
- `elevar_al_cuadrado()`
- `factorial_recursivo()`

## Instalación

1. **Crear entorno virtual:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate 
   # .venv\Scripts\activate 
   ```

2. **Instalar dependencias:**
   ```bash
   pip install streamlit pandas
   ```

## Ejecución

Para ejecutar la aplicación:

```bash
streamlit run app.py
```

La aplicación estará disponible en: http://localhost:8501

## Conceptos Implementados

### Variables y Tipos de Datos
- Strings, números, booleanos
- Operaciones aritméticas

### Estructuras de Datos
- Listas (mutables)
- Tuplas (inmutables)
- Diccionarios (clave-valor)
- Sets (únicos)

### Control de Flujo
- Condicionales if/elif/else
- Bucles for y while
- Break y continue

### Funciones
- Definición de funciones
- Parámetros y return
- Funciones lambda
- Funciones recursivas

### Programación Funcional
- map()
- filter()
- lambda expressions

### POO (Programación Orientada a Objetos)
- Clases y objetos
- Métodos y atributos
- Encapsulamiento
- Métodos especiales (__init__, __str__)


## Autor

Jorge Fabian Hiromoto Coronel

## Licencia

Proyecto - 2026
