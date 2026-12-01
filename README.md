# Plataforma Analítica Multipaís de Satisfacción de Clientes (CSAT / NPS)

**Arquitectura Business Intelligence End-to-End · Modelado Dimensional en PostgreSQL · Conmutación Bilingüe Dinámica (ES/EN) · Seguridad a Nivel de Fila (RLS)**

Desarrollado por **[Elherian — Data & Analytics Consulting](https://elherian.cl)** | *Donde los datos cuentan su historia*

---

## 1. Desafío de Negocio

Las organizaciones que operan estudios de experiencia y satisfacción de clientes en múltiples países y unidades de negocio suelen enfrentar cuatro cuellos de botella críticos:
* **Fragmentación de datos:** Cuestionarios heterogéneos y escalas de evaluación dispares entre filiales que impiden consolidar indicadores ejecutivos comparables.
* **Reportabilidad estática y duplicada:** Necesidad de mantener versiones separadas de un mismo tablero para audiencias de habla hispana e inglesa.
* **Riesgo de exposición de información:** Dificultad para compartir resultados con gerentes regionales o clientes externos sin comprometer la confidencialidad de otras unidades de negocio.
* **Dependencia de consolidación manual:** Procesos lentos en hojas de cálculo que retrasan la detección temprana de caídas en la satisfacción o fugas de clientes.

---

## 2. Solución & Arquitectura Técnica

Esta Prueba de Concepto (PoC) demuestra una arquitectura analítica escalable, construida sobre **datos sintéticos reproducibles**, que unifica la captura multi-unidad en un modelo dimensional centralizado y entrega visualización ejecutiva gobernada en **Power BI Desktop**:

```text
[Encuestas Multipaís / 11 Unidades]
               │
               ▼  (Homologación & Normalización 0–100%)
   [PostgreSQL — Star Schema]
   ├── fact_survey_responses (Hechos CSAT / NPS)
   ├── dim_business_unit (Unidades & Países)
   ├── dim_calendar (Series Temporales)
   └── dim_i18n_dictionary (Traducción Dinámica ES/EN)
               │
               ▼  (Modelo Semántico + DAX + RLS)
    [Power BI Desktop Dashboard]
    ├── Vista Ejecutiva Consolidada vs. Unidad
    ├── Selector Dinámico de Idioma (Español / Inglés)
    └── Row-Level Security (Aislamiento por Rol/País)
