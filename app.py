from google.cloud import bigquery
from flask import Flask, request, render_template_string

app = Flask(__name__)
client = bigquery.Client()

@app.route("/")
def index():
    palabra = request.args.get("q", "").strip().lower()

    if palabra:
        query = f"""
        SELECT
          ciudad_entidad AS municipio,
          entidad,
          nombre_del_procedimiento AS proceso,
          fase,
          ROUND(precio_base / 1000000, 2) AS presupuesto_millones_cop
        FROM `portafolio-datos-gcp-telem.gov_datos_abiertos.procesos_antioquia`
        WHERE LOWER(nombre_del_procedimiento) LIKE '%{palabra}%'
           OR LOWER(ciudad_entidad) LIKE '%{palabra}%'
        ORDER BY presupuesto_millones_cop DESC
        LIMIT 30
        """
        titulo = f"Oportunidades encontradas para: '{palabra}'"
    else:
        query = """
        SELECT
          ciudad_entidad AS municipio,
          COUNT(*) AS total_procesos,
          ROUND(SUM(precio_base) / 1000000, 2) AS presupuesto_total_millones_cop,
          ROUND(MAX(precio_base) / 1000000, 2) AS contrato_mayor_millones_cop
        FROM `portafolio-datos-gcp-telem.gov_datos_abiertos.procesos_antioquia`
        GROUP BY municipio
        ORDER BY presupuesto_total_millones_cop DESC
        LIMIT 25
        """
        titulo = "Radar de Contratación Pública por Municipio en Antioquia (Top 25)"

    df = client.query(query).to_dataframe()
    tabla_html = df.to_html(index=False, classes="table")
    return render_template_string("""
    <style>
      body { font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; }
      h2 { color: #0f4c81; }
      form { margin-bottom: 20px; }
      input { padding: 10px; width: 340px; border: 1px solid #ccc; border-radius: 4px; }
      button { padding: 10px 18px; background: #0f4c81; color: white; border: none; border-radius: 4px; cursor: pointer; }
      table { border-collapse: collapse; width: 100%; max-width: 1050px; background: white; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
      th, td { border: 1px solid #dee2e6; padding: 10px 14px; text-align: left; font-size: 13px; }
      th { background-color: #0f4c81; color: white; }
      tr:nth-child(even) { background-color: #f8f9fa; }
    </style>
    <h2>{{ titulo }}</h2>
    <form method="get">
      <input type="text" name="q" placeholder="Buscar por municipio o palabra (ej. alimentos, mantenimiento, Rionegro)..." value="{{ palabra }}">
      <button type="submit">Filtrar oportunidades</button>
    </form>
    {{ tabla | safe }}
    """, titulo=titulo, tabla=tabla_html, palabra=palabra)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)