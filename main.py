# Importamos nuestras herramientas (igual que hizo tu compañera)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PUNTO 1) DATOS
# ==========================================
# Generamos el array con las edades reales de todos tus compañeros
edades = np.array([
    21, 20, 20, 19, 28, 21, 18, 21, 25, 19, 
    20, 20, 21, 19, 19, 21, 19, 25, 25, 19, 
    19, 20, 21, 20, 19, 24, 22, 19, 34, 20, 
    26, 27, 20, 20, 25, 25, 19, 19, 24, 19, 
    23, 19, 19, 19, 30, 20, 22
])

print("--- 1) DATOS ---")
print("Edades de los estudiantes: \n", edades)
print("-" * 30)

# ==========================================
# PUNTO 2) MEDIDAS ESTADÍSTICAS
# ==========================================
# Realizamos los cálculos automáticos
media = np.mean(edades)
mediana = np.median(edades)
moda = pd.Series(edades).mode()[0]
varianza = np.var(edades)
desviacion = np.std(edades)
rango = np.max(edades) - np.min(edades)

# Mostramos por pantalla como pide el profe
print("\n--- 2) MEDIDAS ESTADÍSTICAS ---")
print(f"Media: {media:.2f}")
print(f"Mediana: {mediana}")
print(f"Moda: {moda}")
print(f"Varianza: {varianza:.2f}")
print(f"Desviación estándar: {desviacion:.2f}")
print(f"Rango: {rango}")
print("-" * 30)

# ==========================================
# PUNTO 3) PERCENTILES
# ==========================================
q1 = np.percentile(edades, 25)
q2 = np.percentile(edades, 50)
q3 = np.percentile(edades, 75)

print("\n--- 3) PERCENTILES ---")
print(f"Percentil 25 (Q1): {q1}")
print(f"Percentil 50 (Q2): {q2}")
print(f"Percentil 75 (Q3): {q3}")
print("-" * 30)

# ==========================================
# PUNTO 4) GRÁFICO
# ==========================================
# Creamos el histograma
plt.hist(edades, bins=16, color="skyblue", edgecolor="black")

# Agregamos Título y Ejes (Puntito obligatorio del PDF)
plt.title("Distribución de Edades de Estudiantes de 2do Año")
plt.xlabel("Edades (en años)")
plt.ylabel("Frecuencia (Cantidad de alumnos)")

# Marcamos una línea roja para ver dónde está el promedio
plt.axvline(media, color='red', linestyle='dashed', linewidth=2, label='Media')
plt.legend()

# Mostramos el gráfico
plt.show()