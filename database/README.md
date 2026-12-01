# Capa de Datos y Modelo Dimensional (PostgreSQL)

Scripts DDL para desplegar el esquema en estrella (*Star Schema*) y la matriz de seguridad dinámica (RLS).

## Orden de Ejecución
1. **Tablas Físicas (Capa Base):**
   * `fact_respuestas.sql` — Tabla transaccional de encuestas multipaís con escalas de origen heterogéneas (`1–7` y `0–10`).
   * `dim_seguridad_rls.sql` — Matriz nominativa de permisos por `email_usuario`, `pais` y `unidad_negocio`.
2. **Vistas Analíticas (Capa Semántica):**
   * `vw_dim_pais.sql` — Dimensión maestra de países (*Chile, Perú, Brasil*).
   * `vw_dim_unidad_negocio.sql` — Dimensión de unidades (*Energía, Minería, Servicios*).
   * `vw_dim_calendario.sql` — Dimensión temporal derivada (`anio`, `anio_mes`, `mes_num`, `mes_nombre`, `trimestre`).
   * `vw_fact_respuestas.sql` — Vista de hechos con normalización porcentual unificada (`puntaje_normalizado` en escala `0–100%`).
