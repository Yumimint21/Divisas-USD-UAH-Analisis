import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Cargar los archivos CSV
file_usd_uah = './USD_UAH.csv'
file_usd_mxn = './USD_MXN-2.csv'
file_rub_mxn = './RUB_MXN.csv'

# Cargar y limpiar los datos de USD/UAH
data_usd_uah = pd.read_csv(file_usd_uah)
data_usd_uah['Máximo'] = data_usd_uah['Máximo'].str.replace('[(),]', '', regex=True).astype(float)
data_usd_uah['Fecha'] = pd.to_datetime(data_usd_uah['Fecha'], format='%d.%m.%Y')
data_usd_uah['Zscore'] = (data_usd_uah['Máximo'] - data_usd_uah['Máximo'].mean()) / data_usd_uah['Máximo'].std()
data_usd_uah_filtered = data_usd_uah[np.abs(data_usd_uah['Zscore']) < 3]
data_usd_uah_filtered['Máximo_Normalizado_Zscore'] = (data_usd_uah_filtered['Máximo'] - data_usd_uah_filtered['Máximo'].mean()) / data_usd_uah_filtered['Máximo'].std()

# Cargar y limpiar los datos de USD/MXN
usd_mxn_data = pd.read_csv(file_usd_mxn, encoding='utf-8')
usd_mxn_data['Fecha'] = pd.to_datetime(usd_mxn_data['Fecha'], format='%d.%m.%Y')
usd_mxn_data['Máximo'] = pd.to_numeric(usd_mxn_data['Máximo'], errors='coerce')
usd_mxn_data.dropna(subset=['Máximo'], inplace=True)
usd_mxn_data.set_index('Fecha', inplace=True)
usd_mxn_weekly = usd_mxn_data.resample('W').max()
usd_mxn_normalized = (usd_mxn_weekly['Máximo'] - usd_mxn_weekly['Máximo'].min()) / (usd_mxn_weekly['Máximo'].max() - usd_mxn_weekly['Máximo'].min())

# Cargar y limpiar los datos de RUB/MXN
rub_mxn_data = pd.read_csv(file_rub_mxn, encoding='utf-8')
rub_mxn_data['Fecha'] = pd.to_datetime(rub_mxn_data['Fecha'], format='%d.%m.%Y')
rub_mxn_data['Máximo'].replace(0, pd.NA, inplace=True)
rub_mxn_data['Máximo'] = rub_mxn_data['Máximo'].interpolate()
rub_mxn_data['Máximo'] = pd.to_numeric(rub_mxn_data['Máximo'], errors='coerce')
rub_mxn_data_filtered = rub_mxn_data[rub_mxn_data['Máximo'] < 1]
rub_mxn_normalized = (rub_mxn_data_filtered['Máximo'] - rub_mxn_data_filtered['Máximo'].min()) / (rub_mxn_data_filtered['Máximo'].max() - rub_mxn_data_filtered['Máximo'].min())

# Graficar los tres conjuntos de datos normalizados en un solo gráfico
plt.figure(figsize=(14, 7))

# Graficar USD/UAH normalizado
plt.plot(data_usd_uah_filtered['Fecha'], data_usd_uah_filtered['Máximo_Normalizado_Zscore'], label='USD/UAH Normalizado', color='green')

# Graficar USD/MXN normalizado
plt.plot(usd_mxn_weekly.index, usd_mxn_normalized, label='USD/MXN Normalizado', color='blue')

# Graficar RUB/MXN normalizado
plt.plot(rub_mxn_data_filtered['Fecha'], rub_mxn_normalized, label='RUB/MXN Normalizado', color='red')

# Personalizar la gráfica
plt.title('Valores Normalizados de "Máximo" USD/UAH, USD/MXN y RUB/MXN', fontsize=16)
plt.xlabel('Fecha', fontsize=14)
plt.ylabel('Valor Normalizado', fontsize=14)
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Mostrar la gráfica
plt.show()