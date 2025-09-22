import pandas as pd
import matplotlib.pyplot as plt

# Leer el archivo CSV de USD/MXN
usd_file_path = './USD_MXN-2.csv'
try:
    usd_mxn_data = pd.read_csv(usd_file_path, encoding='utf-8')
except UnicodeDecodeError:
    usd_mxn_data = pd.read_csv(usd_file_path, encoding='ISO-8859-1')

# Convertir la columna 'Fecha' a formato datetime
usd_mxn_data['Fecha'] = pd.to_datetime(usd_mxn_data['Fecha'], format='%d.%m.%Y')

# Convertir la columna "Máximo" a numérico, forzando errores a NaN
usd_mxn_data['Máximo'] = pd.to_numeric(usd_mxn_data['Máximo'], errors='coerce')

# Eliminar filas con valores NaN en la columna 'Máximo'
usd_mxn_data.dropna(subset=['Máximo'], inplace=True)

# Agrupar los datos por semana, tomando los valores máximos de cada semana
usd_mxn_data.set_index('Fecha', inplace=True)
usd_mxn_weekly = usd_mxn_data.resample('W').max()  # 'W' es para semanas

# Normalizar los valores de "Máximo" USD/MXN
usd_mxn_normalized = (usd_mxn_weekly['Máximo'] - usd_mxn_weekly['Máximo'].min()) / (usd_mxn_weekly['Máximo'].max() - usd_mxn_weekly['Máximo'].min())

# Leer el archivo CSV de RUB/MXN
rub_file_path = './RUB_MXN.csv'
try:
    rub_mxn_data = pd.read_csv(rub_file_path, encoding='utf-8')
except UnicodeDecodeError:
    rub_mxn_data = pd.read_csv(rub_file_path, encoding='ISO-8859-1')

# Convertir la columna 'Fecha' a formato datetime
rub_mxn_data['Fecha'] = pd.to_datetime(rub_mxn_data['Fecha'], format='%d.%m.%Y')

# Reemplazar valores de "Máximo" que son 0 por NaN (para luego interpolarlos)
rub_mxn_data['Máximo'].replace(0, pd.NA, inplace=True)

# Reparar los valores faltantes de la columna "Máximo" usando interpolación
rub_mxn_data['Máximo'] = rub_mxn_data['Máximo'].interpolate()

# Convertir la columna "Máximo" a numérico, forzando NaN donde hay errores
rub_mxn_data['Máximo'] = pd.to_numeric(rub_mxn_data['Máximo'], errors='coerce')

# Normalizar los valores de "Máximo" RUB/MXN
rub_mxn_data_filtered = rub_mxn_data[rub_mxn_data['Máximo'] < 1]  # Aplicar el umbral
rub_mxn_normalized = (rub_mxn_data_filtered['Máximo'] - rub_mxn_data_filtered['Máximo'].min()) / (rub_mxn_data_filtered['Máximo'].max() - rub_mxn_data_filtered['Máximo'].min())

# Graficar ambos conjuntos de datos normalizados en el mismo gráfico
plt.figure(figsize=(14, 7))

# Graficar USD/MXN normalizado
plt.plot(usd_mxn_weekly.index, usd_mxn_normalized, 
         label='Máximo USD/MXN Normalizado (Recuperdo)', color='blue')

# Graficar RUB/MXN normalizado
plt.plot(rub_mxn_data_filtered['Fecha'], rub_mxn_normalized, 
         label='Máximo RUB/MXN Normalizado (remuestreo)', color='red')

# Personalizar la gráfica
plt.xlabel('Fecha')
plt.ylabel('Valor Normalizado')
plt.title('Valores Normalizados de "Máximo" USD/MXN y RUB/MXN')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

# Mostrar la gráfica
plt.show()