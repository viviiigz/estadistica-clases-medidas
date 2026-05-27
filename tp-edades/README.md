
# Trabajo Práctico: Estadística con Edades 

Este proyecto consiste en un análisis estadístico descriptivo realizado sobre un conjunto de datos reales correspondientes a las edades de los estudiantes de segundo año de la Tecnicatura Superior en Desarrollo de Software Multiplataforma (TSDSM) del **Instituto Politécnico Formosa**.

## 🎯 Objetivos de la Actividad
Según las consignas establecidas, los objetivos principales son:
1. **Procesamiento de Datos:** Generar y manipular un conjunto de datos (array) con las edades de los alumnos.
2. **Cálculo Matemático:** Obtener medidas de tendencia central (media, mediana, moda) y medidas de dispersión (varianza, desviación estándar, rango).
3. **Análisis de Posición:** Calcular e interpretar los percentiles Q1 (25%), Q2 (50%) y Q3 (75%).
4. **Visualización:** Crear un histograma que permita interpretar visualmente cómo se distribuyen las edades en el curso.

## 🛠️ Tecnologías Utilizadas
Para el desarrollo de esta solución se utilizó el lenguaje de programación **Python** junto con las siguientes librerías científicas:
* **NumPy:** Para el manejo eficiente de los datos numéricos y cálculos matemáticos complejos.
* **Pandas:** Para la obtención de la moda y manipulación de series de datos.
* **Matplotlib:** Para la generación de gráficos estadísticos de alta calidad.

## 📈 Desarrollo y Funcionalidad
El script principal (`main.py`) realiza las siguientes acciones:
* **Carga de Datos:** Se procesan las edades de 47 estudiantes recolectadas en clase.
* **Cálculos Estadísticos:** Se aplican funciones automáticas de las librerías para garantizar precisión matemática.
* **Visualización:** Se genera un histograma con 16 contenedores (bins) para representar fielmente la frecuencia de cada edad (desde los 18 hasta los 34 años). Se incluyó una línea roja punteada para marcar la **Media** del curso en el gráfico.

## 🚀 Cómo hacerlo funcionar

Si quieres ejecutar este proyecto en tu computadora local, sigue estos pasos:

### 1. Requisitos Previos
Asegúrate de tener instalado Python en tu sistema (se recomienda versión 3.10 o superior).

### 2. Instalación de Dependencias
Abre tu terminal y ejecuta el siguiente comando para instalar las librerías necesarias:
```bash
pip install numpy pandas matplotlib
```
### 3. Ejecución
Dentro de la carpeta del proyecto, ejecuta el script con el siguiente comando:
```bash
python main.py
```
### 📝 Conclusiones del Análisis

Tras la ejecución del código, se observa que:
```bash
La variable representada es cuantitativa discreta.

La Media (~21.57) es mayor que la Mediana (20), lo que indica una distribución con asimetría positiva debido a la presencia de alumnos mayores.

La mayor concentración de edades se encuentra en el rango de los 19 y 20 años.

```
