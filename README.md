# Señales y sistemas
# Actividad Formativa 3 - Implementación y evaluación de filtros digitales

## Autor
Patricia Hernandez Hernandez

## Descripción

Este proyecto tiene como objetivo diseñar e implementar filtros digitales utilizando Python y la biblioteca SciPy para analizar señales con ruido.

Se implementan los siguientes filtros Butterworth:

- Filtro pasa bajos
- Filtro pasa altos
- Filtro pasa bandas

Posteriormente, se comparan las señales antes y después del filtrado mediante gráficas para evaluar la efectividad de cada filtro.

## Herramientas utilizadas

- Python
- NumPy
- SciPy
- Matplotlib

## Archivos del proyecto

- `filtros_digitales.py`: Contiene el código principal para generar la señal, diseñar los filtros y mostrar los resultados.
- `README.md`: Describe el propósito y funcionamiento del proyecto.

## Instalación

Instalar las dependencias con:

```bash
pip install numpy scipy matplotlib
```

## Ejecución

Ejecutar el programa con:

```bash
python filtros_digitales.py
```

## Resultados

El programa genera:

- Señal original con ruido.
- Señal filtrada con filtro pasa bajos.
- Señal filtrada con filtro pasa altos.
- Señal filtrada con filtro pasa bandas.
- Respuesta en frecuencia del filtro Butterworth.

## Objetivo

Aplicar los conceptos de diseño de filtros digitales y analizar el comportamiento de diferentes filtros sobre una señal contaminada con ruido blanco.