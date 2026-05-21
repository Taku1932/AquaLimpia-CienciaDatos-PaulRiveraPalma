# Proyecto de Ciencia de Datos - AquaLimpia S.A.

**Estudiante:** Paul Rivera Palma  
**Asignatura:** Ciencia de Datos  
**Semana:** 8  

## Objetivo del proyecto

Analizar el desempeño de las plantas de tratamiento de aguas residuales de AquaLimpia S.A., identificando patrones asociados a la DBO de salida, eficiencia del tratamiento y cumplimiento normativo.

## Dataset utilizado

El archivo utilizado es `dataset_set_A_aguas_residuales.xlsx`, el cual contiene registros operacionales y ambientales de distintas plantas de tratamiento.

## Variables principales

- `fecha_registro`
- `planta`
- `caudal_entrada_m3_d`
- `DBO_entrada_mg_L`
- `SST_entrada_mg_L`
- `pH_entrada`
- `energia_aeracion_kWh`
- `lodos_generados_kg_d`
- `DBO_salida_mg_L`
- `cumplimiento_norma`

## Librerías utilizadas

- pandas
- numpy
- scipy
- joblib
- matplotlib
- seaborn
- openpyxl

## Proceso analítico

1. Carga del dataset.
2. Revisión inicial de columnas, tipos de datos y registros.
3. Limpieza básica y eliminación de duplicados.
4. Evaluación de calidad de datos.
5. Cálculo de eficiencia del tratamiento.
6. Análisis comparativo por planta.
7. Revisión de correlaciones entre variables operacionales.
8. Creación de dashboard exploratorio.
9. Exportación de reportes para Operaciones y Gestión Ambiental.
10. Documentación del proyecto y respaldo en GitHub.

## Estructura del repositorio

```text
AquaLimpia-CienciaDatos-PaulRiveraPalma/
├── data/
│   └── dataset_set_A_aguas_residuales.xlsx
├── notebooks/
│   └── analisis_aqualimpia.ipynb
├── scripts/
│   └── funciones_aguas.py
├── outputs/
│   └── archivos generados por el análisis
├── requirements.txt
└── README.md
```

## Resultados esperados

El análisis permite comparar el comportamiento de las plantas, identificar diferencias en DBO de salida, eficiencia del tratamiento y cumplimiento normativo. Además, se generan reportes separados para apoyar decisiones del área de Operaciones y del área de Gestión Ambiental.

## Limitaciones

El análisis es exploratorio y depende únicamente del dataset entregado. No se incorporan variables externas como mantenciones, condiciones climáticas, fallas de equipos o características detalladas del agua residual recibida. Por eso, las conclusiones deben interpretarse como apoyo a la toma de decisiones y no como diagnóstico absoluto.
