#Materia: Señales y sistemas
#Autor: Patricia Hernandez
# Tema: Implementación y evaluación de filtros digitales
# Filtros: Pasa bajos, Pasa altos y Pasa bandas
# Método: Butterworth (IIR)
#Importamos las librerias que vamos a ocupar
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt, freqz

# 1. GENERACIÓN DE LA SEÑAL DE PRUEBA
# Frecuencia de muestreo
fs = 1000  # Hz

# Tiempo de la señal (2 segundos)
t = np.linspace(0, 2, 2 * fs)

# Señal compuesta:
# Frecuencia baja = 5 Hz
# Frecuencia alta = 50 Hz
senal_original = (
    np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 50 * t))
# 2. ADICIÓN DE RUIDO BLANCO
ruido = 0.5 * np.random.normal(size=len(t))
senal_ruidosa = senal_original + ruido

# FUNCIÓN PARA CREAR FILTROS BUTTERWORTH
def crear_filtro(tipo, frecuencia_corte):
    nyquist = fs / 2
    frecuencia_normalizada = np.array(frecuencia_corte) / nyquist
    
    b, a = butter(
        N=4,
        Wn=frecuencia_normalizada,
        btype=tipo)   
    return b, a

# 3. DISEÑO DE FILTROS
# Filtro pasa bajos
b_low, a_low = crear_filtro('low',10)
# Filtro pasa altos
b_high, a_high = crear_filtro('high',20)

# Filtro pasa bandas
b_band, a_band = crear_filtro(
    'bandpass',
    [10, 60])

# 4. APLICACIÓN DE LOS FILTROS
senal_pasa_bajos = filtfilt(
    b_low,
    a_low,
    senal_ruidosa)
senal_pasa_altos = filtfilt(
    b_high,
    a_high,
    senal_ruidosa)
senal_pasa_bandas = filtfilt(
    b_band,
    a_band,
    senal_ruidosa)
# 5. GRAFICAR RESULTADOS
plt.figure(figsize=(12,10))
# Señal original con ruido
plt.subplot(4,1,1)
plt.plot(t,senal_ruidosa)
plt.title("Señal original con ruido blanco")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
## Guardamos la imagen
plt.savefig("Imagenes/senal_original.png", dpi=300, bbox_inches="tight")
plt.show()

# Pasa bajos
plt.subplot(4,1,2)
plt.plot(t,senal_pasa_bajos)
plt.title("Filtro Butterworth Pasa Bajos (10 Hz)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.savefig("Imagenes/filtro_pasa_bajos.png", dpi=300, bbox_inches="tight")
plt.show()

# Pasa altos
plt.subplot(4,1,3)
plt.plot(t,senal_pasa_altos)
plt.title("Filtro Butterworth Pasa Altos (20 Hz)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.savefig("Imagenes/filtro_pasa_altos.png", dpi=300, bbox_inches="tight")
plt.show()

# Pasa bandas
plt.subplot(4,1,4)
plt.plot(t,senal_pasa_bandas)
plt.title("Filtro Butterworth Pasa Bandas (10-60 Hz)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.savefig("Imagenes/filtro_pasa_bandas.png", dpi=300, bbox_inches="tight")
plt.show()
plt.tight_layout()
plt.show()

# 6. RESPUESTA EN FRECUENCIA DEL FILTRO PASA BAJOS
w, h = freqz(b_low,a_low,worN=8000)
plt.figure(figsize=(8,4))
# Guarda la imagen
plt.savefig("Imagenes/respuesta_frecuencia.png", dpi=300, bbox_inches="tight")
plt.show()
plt.plot((w/np.pi)*(fs/2),abs(h))
plt.title("Respuesta en frecuencia del filtro pasa bajos")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Ganancia")
plt.grid()
plt.show()