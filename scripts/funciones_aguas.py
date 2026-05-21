"""
Asignatura: Ciencia de Datos - Semana 8
"""

import pandas as pd
import numpy as np
from scipy.stats import pearsonr
import joblib


def cargar_datos(ruta_archivo):
    """Carga el dataset desde un archivo Excel."""
    return pd.read_excel(ruta_archivo)


def limpiar_datos(df):
    """
    Realiza una limpieza básica del dataset:
    - copia el DataFrame para no modificar el original,
    - convierte la fecha a formato datetime,
    - elimina duplicados,
    - ordena los registros por fecha.
    """
    df_limpio = df.copy()
    df_limpio["fecha_registro"] = pd.to_datetime(df_limpio["fecha_registro"], errors="coerce")
    df_limpio = df_limpio.drop_duplicates()
    df_limpio = df_limpio.sort_values("fecha_registro")
    return df_limpio


def evaluar_calidad_datos(df):
    """Entrega un resumen simple de calidad de datos."""
    resumen = pd.DataFrame({
        "columna": df.columns,
        "tipo_dato": [str(df[col].dtype) for col in df.columns],
        "valores_nulos": [df[col].isnull().sum() for col in df.columns],
        "porcentaje_nulos": [round(df[col].isnull().mean() * 100, 2) for col in df.columns],
        "valores_unicos": [df[col].nunique() for col in df.columns]
    })
    return resumen


def calcular_indicadores(df):
    """
    Agrega indicadores útiles para el análisis operacional y ambiental.
    La eficiencia se calcula comparando DBO de entrada y DBO de salida.
    """
    df_ind = df.copy()
    df_ind["eficiencia_tratamiento_pct"] = np.where(
        df_ind["DBO_entrada_mg_L"] > 0,
        ((df_ind["DBO_entrada_mg_L"] - df_ind["DBO_salida_mg_L"]) / df_ind["DBO_entrada_mg_L"]) * 100,
        np.nan
    )
    df_ind["estado_cumplimiento"] = np.where(
        df_ind["cumplimiento_norma"] == 1,
        "Cumple",
        "No cumple"
    )
    return df_ind


def resumen_por_planta(df):
    """Calcula métricas promedio y porcentaje de cumplimiento por planta."""
    resumen = df.groupby("planta").agg(
        registros=("planta", "count"),
        caudal_promedio_m3_d=("caudal_entrada_m3_d", "mean"),
        dbo_entrada_promedio=("DBO_entrada_mg_L", "mean"),
        dbo_salida_promedio=("DBO_salida_mg_L", "mean"),
        eficiencia_promedio_pct=("eficiencia_tratamiento_pct", "mean"),
        energia_promedio_kwh=("energia_aeracion_kWh", "mean"),
        lodos_promedio_kg_d=("lodos_generados_kg_d", "mean"),
        cumplimiento_promedio_pct=("cumplimiento_norma", lambda x: x.mean() * 100)
    ).reset_index()
    return resumen.round(2)


def calcular_correlaciones(df, variables):
    """Calcula matriz de correlación para variables numéricas seleccionadas."""
    return df[variables].corr().round(3)


def correlacion_pearson(df, variable_x, variable_y):
    """Calcula correlación de Pearson y p-valor entre dos variables."""
    datos = df[[variable_x, variable_y]].dropna()
    correlacion, p_valor = pearsonr(datos[variable_x], datos[variable_y])
    return round(correlacion, 3), round(p_valor, 5)


def exportar_reportes(df, carpeta_salida="outputs"):
    """
    Exporta archivos para dos áreas de la empresa:
    - Operaciones
    - Gestión Ambiental
    """
    operaciones = df[[
        "fecha_registro",
        "planta",
        "caudal_entrada_m3_d",
        "DBO_entrada_mg_L",
        "DBO_salida_mg_L",
        "energia_aeracion_kWh",
        "lodos_generados_kg_d",
        "eficiencia_tratamiento_pct"
    ]]

    gestion_ambiental = df[[
        "fecha_registro",
        "planta",
        "DBO_salida_mg_L",
        "estado_cumplimiento",
        "cumplimiento_norma"
    ]]

    ruta_operaciones = f"{carpeta_salida}/reporte_operaciones.xlsx"
    ruta_ambiental = f"{carpeta_salida}/reporte_gestion_ambiental.xlsx"

    operaciones.to_excel(ruta_operaciones, index=False)
    gestion_ambiental.to_excel(ruta_ambiental, index=False)

    return ruta_operaciones, ruta_ambiental


def guardar_objeto_joblib(objeto, ruta_archivo):
    """Guarda un objeto del análisis utilizando Joblib."""
    joblib.dump(objeto, ruta_archivo)
