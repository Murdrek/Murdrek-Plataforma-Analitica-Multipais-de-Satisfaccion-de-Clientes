-- View: public.vw_dim_unidad_negocio

-- DROP VIEW public.vw_dim_unidad_negocio;

CREATE OR REPLACE VIEW public.vw_dim_unidad_negocio
 AS
 SELECT DISTINCT dense_rank() OVER (ORDER BY unidad_negocio) AS id_unidad,
    unidad_negocio
   FROM fact_respuestas
  WHERE unidad_negocio IS NOT NULL;

ALTER TABLE public.vw_dim_unidad_negocio
    OWNER TO postgres;

GRANT SELECT ON TABLE public.vw_dim_unidad_negocio TO phipoc;
GRANT ALL ON TABLE public.vw_dim_unidad_negocio TO postgres;

