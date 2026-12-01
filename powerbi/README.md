# Capa Semántica, Medidas DAX y Gobierno RLS (Power BI)

Este directorio documenta la lógica de negocio implementada en Power BI Desktop sobre el modelo estrella de PostgreSQL:

* **`medidas_dax_y_rls.dax`:**
  * **KPIs Homologados:** Cálculo de `Total Respuestas`, `Satisfacción %`, `CSAT %` (umbral ≥ 80 % normalizado) y `NPS` (Promotores ≥ 90 % menos Detractores ≤ 60 %).
  * **Conmutación Multidioma (ES / EN):** Etiquetas y encabezados dinámicos gobernados mediante `Dim_Idioma` sin duplicar páginas ni visuales.
  * **Seguridad Dinámica (RLS):** Filtro nominativo por `USERPRINCIPALNAME()` cruzado contra `public.dim_seguridad_rls` por País y Unidad de Negocio.
