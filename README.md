# Radar Interactivo de Contratación Pública en Antioquia (SECOP II + BigQuery + Docker)

Aplicación web interactiva de inteligencia comercial B2G que ingesta procesos de contratación pública de los municipios de Antioquia desde **Datos Abiertos Colombia (`datos.gov.co`)**, los almacena en **Google Cloud BigQuery** y permite filtrar oportunidades en tiempo real por municipio o palabra clave.

## Arquitectura y Stack
* **Ingesta y Limpieza:** Python 3.11 (`urllib`, `pandas`) consumiendo la API abierta de SECOP II (`px32-j243`).
* **Analítica SQL:** Google Cloud BigQuery (`GROUP BY`, `SUM`, `MAX`, filtros dinámicos `LIKE`).
* **Backend y Contenedor:** Flask y Docker.

## Demostración en Vivo

![Radar de Contratación Pública por Municipio en Antioquia](demo-radar-municipios.png)
