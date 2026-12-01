-- View: public.vw_dim_pais

-- DROP VIEW public.vw_dim_pais;

CREATE OR REPLACE VIEW public.vw_dim_pais
 AS
 SELECT DISTINCT dense_rank() OVER (ORDER BY pais) AS id_pais,
    pais
   FROM fact_respuestas
  WHERE pais IS NOT NULL;

ALTER TABLE public.vw_dim_pais
    OWNER TO postgres;

GRANT SELECT ON TABLE public.vw_dim_pais TO phipoc;
GRANT ALL ON TABLE public.vw_dim_pais TO postgres;

