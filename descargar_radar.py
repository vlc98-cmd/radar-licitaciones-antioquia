import urllib.request
import pandas as pd

url = "https://www.datos.gov.co/resource/px32-j243.csv?$limit=1500"

print("Consultando procesos de contratacion en los municipios de Antioquia...")
urllib.request.urlretrieve(url, "procesos_antioquia_raw.csv")

df = pd.read_csv("procesos_antioquia_raw.csv")

columnas = [
    "ciudad_entidad",
    "entidad",
    "nombre_del_procedimiento",
    "fase",
    "precio_base",
    "urlproceso"
]
cols_ok = [c for c in columnas if c in df.columns]
df_limpio = df[cols_ok].dropna(subset=["ciudad_entidad", "entidad"])

if "precio_base" in df_limpio.columns:
    df_limpio["precio_base"] = pd.to_numeric(df_limpio["precio_base"], errors="coerce").fillna(0)

df_limpio.to_csv("procesos_antioquia_limpio.csv", index=False)
print(f"Listo: {len(df_limpio)} procesos limpios cubriendo {df_limpio['ciudad_entidad'].nunique()} municipios/ciudades.")