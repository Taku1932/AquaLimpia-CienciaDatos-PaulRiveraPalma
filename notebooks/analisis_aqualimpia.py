# Proyecto de Ciencia de Datos - AquaLimpia S.A.
# Semana 8 - Ciencia de Datos

import sys
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Permite importar funciones desde la carpeta scripts
sys.path.append(str(Path("../scripts").resolve()))

from funciones_aguas import (
    cargar_datos,
    limpiar_datos,
    evaluar_calidad_datos,
    calcular_indicadores,
    resumen_por_planta,
    calcular_correlaciones,
    correlacion_pearson,
    exportar_reportes,
    guardar_objeto_joblib
)

# Configuración general
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)

# Rutas del proyecto
RUTA_DATOS = "../data/dataset_set_A_aguas_residuales.xlsx"
CARPETA_SALIDA = "../outputs"
Path(CARPETA_SALIDA).mkdir(exist_ok=True)

# 1. Carga de datos
df_original = cargar_datos(RUTA_DATOS)
print("Dimensiones del dataset original:", df_original.shape)
print(df_original.head())
print(df_original.info())
print(df_original.describe())

# 2. Limpieza y preparación
df_limpio = limpiar_datos(df_original)
df = calcular_indicadores(df_limpio)

print("Dimensiones después de limpieza:", df.shape)
print(df.head())

# 3. Calidad de datos
calidad = evaluar_calidad_datos(df)
print("Resumen de calidad de datos:")
print(calidad)
calidad.to_excel(f"{CARPETA_SALIDA}/calidad_datos.xlsx", index=False)

# 4. Resumen por planta
resumen = resumen_por_planta(df)
print("Resumen por planta:")
print(resumen)
resumen.to_excel(f"{CARPETA_SALIDA}/resumen_por_planta.xlsx", index=False)

# 5. Indicadores generales
cumplimiento_general = df["cumplimiento_norma"].mean() * 100
dbo_salida_promedio = df["DBO_salida_mg_L"].mean()
eficiencia_promedio = df["eficiencia_tratamiento_pct"].mean()

print(f"Cumplimiento normativo general: {cumplimiento_general:.2f}%")
print(f"DBO salida promedio: {dbo_salida_promedio:.2f} mg/L")
print(f"Eficiencia promedio del tratamiento: {eficiencia_promedio:.2f}%")

# 6. Correlaciones
variables_correlacion = [
    "caudal_entrada_m3_d",
    "DBO_entrada_mg_L",
    "SST_entrada_mg_L",
    "pH_entrada",
    "energia_aeracion_kWh",
    "lodos_generados_kg_d",
    "DBO_salida_mg_L",
    "eficiencia_tratamiento_pct"
]

matriz_corr = calcular_correlaciones(df, variables_correlacion)
print("Matriz de correlación:")
print(matriz_corr)
matriz_corr.to_excel(f"{CARPETA_SALIDA}/matriz_correlacion.xlsx")

corr_dbo, p_dbo = correlacion_pearson(df, "DBO_entrada_mg_L", "DBO_salida_mg_L")
print(f"Correlación DBO entrada vs DBO salida: {corr_dbo} | p-valor: {p_dbo}")

# 7. Exportación de reportes por área
ruta_operaciones, ruta_ambiental = exportar_reportes(df, CARPETA_SALIDA)
print("Reporte Operaciones:", ruta_operaciones)
print("Reporte Gestión Ambiental:", ruta_ambiental)

# 8. Dashboard exploratorio: DBO salida promedio por planta
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="planta", y="DBO_salida_mg_L", errorbar=None)
plt.title("DBO promedio de salida por planta")
plt.xlabel("Planta de tratamiento")
plt.ylabel("DBO salida (mg/L)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_dbo_salida_por_planta.png", dpi=300)
plt.show()

# 9. Dashboard exploratorio: eficiencia promedio por planta
plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="planta", y="eficiencia_tratamiento_pct", errorbar=None)
plt.title("Eficiencia promedio del tratamiento por planta")
plt.xlabel("Planta de tratamiento")
plt.ylabel("Eficiencia del tratamiento (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_eficiencia_por_planta.png", dpi=300)
plt.show()

# 10. Dashboard exploratorio: cumplimiento normativo por planta
plt.figure(figsize=(10, 5))
sns.barplot(data=resumen, x="planta", y="cumplimiento_promedio_pct")
plt.title("Cumplimiento normativo promedio por planta")
plt.xlabel("Planta de tratamiento")
plt.ylabel("Cumplimiento normativo (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_cumplimiento_por_planta.png", dpi=300)
plt.show()

# 11. Dispersión: DBO entrada vs DBO salida
plt.figure(figsize=(10, 5))
sns.scatterplot(data=df, x="DBO_entrada_mg_L", y="DBO_salida_mg_L", hue="planta")
plt.title("Relación entre DBO de entrada y DBO de salida")
plt.xlabel("DBO entrada (mg/L)")
plt.ylabel("DBO salida (mg/L)")
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_dispersion_dbo.png", dpi=300)
plt.show()

# 12. Matriz de correlación
plt.figure(figsize=(11, 7))
sns.heatmap(matriz_corr, annot=True, cmap="Blues", fmt=".2f")
plt.title("Matriz de correlación de variables operacionales")
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_matriz_correlacion.png", dpi=300)
plt.show()

# 13. Tendencia temporal de DBO salida
plt.figure(figsize=(12, 5))
sns.lineplot(data=df, x="fecha_registro", y="DBO_salida_mg_L", hue="planta", errorbar=None)
plt.title("Tendencia temporal de DBO de salida por planta")
plt.xlabel("Fecha de registro")
plt.ylabel("DBO salida (mg/L)")
plt.xticks(rotation=35)
plt.tight_layout()
plt.savefig(f"{CARPETA_SALIDA}/dashboard_tendencia_dbo_salida.png", dpi=300)
plt.show()

# 14. Guardar objetos del análisis con Joblib
objetos = {
    "resumen_por_planta": resumen,
    "matriz_correlacion": matriz_corr,
    "cumplimiento_general": cumplimiento_general,
    "dbo_salida_promedio": dbo_salida_promedio,
    "eficiencia_promedio": eficiencia_promedio
}

guardar_objeto_joblib(objetos, f"{CARPETA_SALIDA}/objetos_analisis.joblib")
print("Análisis finalizado correctamente.")
