# Plataforma Analítica Multipaís de Satisfacción y Lealtad de Clientes (CSAT & NPS)

[![Power BI](https://img.shields.io/badge/Power%20BI-Desktop%20%26%20Service-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Star%20Schema-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![DAX](https://img.shields.io/badge/DAX-Biling%C3%BCe%20ES%2FEN-050507?style=for-the-badge)](https://learn.microsoft.com/en-us/dax/)
[![Gobierno](https://img.shields.io/badge/Seguridad-RLS%20Din%C3%A1mico-10B981?style=for-the-badge)](#4-modelo-dimensional-star-schema-y-gobierno-rls)

> **Desarrollado por [Elherian](https://elherian.cl)** — *Donde los datos cuentan su historia.*

---

## 1. Resumen Ejecutivo y Problema de Negocio

Las operaciones regionales con presencia en múltiples países suelen enfrentar tres fricciones críticas al consolidar la experiencia de sus clientes:
1. **Fragmentación metodológica:** Encuestas diseñadas en distintos períodos y escalas heterogéneas (`1–7` vs. `0–10`) que impiden comparar tendencias históricas de forma homogénea.
2. **Silos de información y latencia:** Reportes estáticos dispersos por unidad de negocio que retrasan la detección temprana de detractores y riesgos de fuga (*churn*).
3. **Exposición de datos sensibles:** Dificultad para compartir tableros consolidados con ejecutivos regionales o usuarios externos sin comprometer la confidencialidad entre países o unidades.

**Solución implementada:** Una arquitectura analítica *end-to-end* respaldada por **PostgreSQL** y **Power BI** que normaliza automáticamente las escalas históricas a una métrica unificada (`0–100%`), aplica seguridad nominativa dinámica mediante **Row-Level Security (RLS)** y permite alternar la interfaz ejecutiva entre **Español (`ES`)** e **Inglés (`EN`)** en tiempo real sin duplicar reportes.

---

## 2. Arquitectura Analítica End-to-End

El diseño opera mediante **dos flujos paralelos** que convergen en el motor semántico bilingüe:

* **Entrada 1 — Flujo de Datos e Ingesta:** Extracción automatizada vía API REST desde múltiples cuestionarios multipaís, limpieza y homologación en ETL/Power Query, normalización de escalas históricas y almacenamiento estructurado en un **Modelo en Estrella (Star Schema)** en PostgreSQL.
* **Entrada 2 — Gestión de Usuarios y Accesos:** Autenticación nominativa a través de portal corporativo, resolución de perfil y aplicación de filtros dinámicos (**RLS**) antes de generar el *Embed Token* hacia el usuario final.

![Arquitectura Analítica End-to-End](Asses/ARQUITECTURA.png)

---

## 3. Evidencia Visual de la Solución

### Vista Ejecutiva Consolidada (Español)
Monitor gerencial con indicadores homologados de **Total Respuestas**, **Satisfacción %**, **CSAT %** y **NPS**, segmentación cruzada por **Año**, **País** (*Brasil, Chile, Perú*) y **Unidad de Negocio** (*Energía, Minería, Servicios*), junto con evolución temporal mensual.

![Monitor Ejecutivo ES](Asses/dashboard_es.png)

### Conmutación Dinámica Multidioma (Inglés)
Cambio instantáneo de títulos, subtítulos, etiquetas de tarjetas, segmentadores y ejes de gráficos mediante medidas DAX vinculadas a `Dim_Idioma`, manteniendo una única fuente de verdad (*Single Source of Truth*).

![Monitor Ejecutivo EN](Asses/dashboard_En.png)

### Segmentación Granular & Simulación de Gobernanza Regional (Drill-Down)
Filtrado multidimensional activo (**2026 · Chile · Unidad Servicios**) que demuestra el recálculo dinámico de métricas (`Satisfacción 76,92%`, `CSAT 69,23%`, `NPS +23,08`) y el aislamiento de contexto equivalente a la vista de un usuario regional gobernado por RLS.

![Vista Filtrada Regional](Asses/dashboard_filtrado.png)

---

## 4. Modelo Dimensional (Star Schema) y Gobierno RLS

El modelo de datos separa estrictamente los hechos transaccionales de las dimensiones maestras y de la matriz de permisos:

* **Tabla de Hechos (`public.vw_fact_respuestas`):** Centraliza las respuestas homologadas (`nota_satisfaccion`, `puntaje_normalizado`, `escala_origen`, `comentario` e `idioma_preferido`).
* **Dimensiones Maestras:** `public.vw_dim_pais`, `public.vw_dim_unidad_negocio` y `public.vw_dim_calendario`.
* **Gobierno y Seguridad (`public.dim_seguridad_rls`):** Mapea cada `email_usuario` con los países y unidades autorizadas mediante reglas DAX dinámicas (`[email_usuario] = USERPRINCIPALNAME()`).
* **Capa Semántica (`_Medidas` & `Dim_Idioma`):** Centraliza el cálculo de KPIs ejecutivos y la traducción dinámica de etiquetas.

![Modelo Estrella PostgreSQL](Asses/Modelo_Estrella.png)

---

## 5. Estructura del Repositorio

```text
├── Asses/                       # Diagramas arquitectónicos y capturas del tablero (ES/EN, Drill-Down & Star Schema)
│   ├── ARQUITECTURA.png
│   ├── Modelo_Estrella.png
│   ├── dashboard_es.png
│   ├── dashboard_En.png
│   └── dashboard_filtrado.png
├── database/                    # Scripts DDL del esquema estrella, vistas analíticas y matriz RLS en PostgreSQL
├── etl/                         # Generación de datos sintéticos y rutinas de normalización de escalas
├── powerbi/                     # Medidas DAX de KPIs (CSAT/NPS), conmutación ES/EN y reglas de seguridad
└── README.md                    # Documentación ejecutiva y técnica del caso de estudio
