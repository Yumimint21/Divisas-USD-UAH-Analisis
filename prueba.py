# Importar bibliotecas necesarias
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Cargar el archivo CSV
file_path = './USD_UAH.csv'
data = pd.read_csv(file_path)

# Mostrar las primeras filas antes de limpiar
print("Datos originales:")
print(data.head())

# Limpiar la columna 'Máximo' eliminando paréntesis y comas
data['Máximo'] = data['Máximo'].str.replace('[(),]', '', regex=True).astype(float)

# Convertir la columna 'Fecha' en tipo datetime
data['Fecha'] = pd.to_datetime(data['Fecha'], format='%d.%m.%Y')

# Calcular Z-score
data['Zscore'] = (data['Máximo'] - data['Máximo'].mean()) / data['Máximo'].std()

# Filtrar outliers, usando un umbral de 3 para Z-score
data_filtered = data[np.abs(data['Zscore']) < 3]

# Normalización Z-score sobre los datos filtrados
data_filtered['Máximo_Normalizado_Zscore'] = (data_filtered['Máximo'] - data_filtered['Máximo'].mean()) / data_filtered['Máximo'].std()

# Calcular la varianza de la columna 'Máximo' antes de filtrar outliers
varianza_original = data['Máximo'].var()
print(f"Varianza original (sin filtrar): {varianza_original}")

# Calcular la varianza de la columna 'Máximo' después de filtrar outliers
varianza_filtrada = data_filtered['Máximo'].var()
print(f"Varianza después de filtrar outliers: {varianza_filtrada}")

# Calcular la varianza de la columna 'Máximo_Normalizado_Zscore'
varianza_normalizada = data_filtered['Máximo_Normalizado_Zscore'].var()
print(f"Varianza de los datos normalizados (Z-score): {varianza_normalizada}")

# Mostrar las primeras filas del DataFrame normalizado
print("\nDatos normalizados (Z-score):")
print(data_filtered[['Fecha', 'Máximo', 'Máximo_Normalizado_Zscore']].head())

# Graficar los datos normalizados
plt.figure(figsize=(12, 6))
plt.plot(data_filtered['Fecha'], data_filtered['Máximo_Normalizado_Zscore'], linestyle='-', color='blue', label='Normalizado')

# Añadir una línea horizontal para representar la varianza normalizada
plt.axhline(y=varianza_normalizada, color='green', linewidth=1.5, linestyle='--', label=f'Varianza Normalizada: {varianza_normalizada:.4f}')

# Personalizar la gráfica
plt.title('Normalización de la Tasa de Cambio USD/UAH con Varianza', fontsize=16)
plt.xlabel('Fecha', fontsize=14)
plt.ylabel('Valor Normalizado', fontsize=14)
plt.axhline(0, color='red', linewidth=0.8, linestyle='--', label='Referencia Z=0')  # Línea en y=0 para referencia
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Mostrar la gráfica
plt.show()
