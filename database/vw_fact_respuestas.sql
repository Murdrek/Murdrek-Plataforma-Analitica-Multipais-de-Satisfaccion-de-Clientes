-- View: public.vw_fact_respuestas

-- DROP VIEW public.vw_fact_respuestas;

CREATE OR REPLACE VIEW public.vw_fact_respuestas
 AS
 SELECT f.id_respuesta,
    f.fecha_respuesta::date AS fecha,
    p.id_pais,
    u.id_unidad,
    f.idioma_preferido,
    f.escala_origen,
    f.nota_satisfaccion,
        CASE
            WHEN f.escala_origen = '1-7'::text THEN round((f.nota_satisfaccion - 1)::numeric / 6::numeric * 100::numeric, 2)
            WHEN f.escala_origen = '0-10'::text THEN round(f.nota_satisfaccion::numeric / 10::numeric * 100::numeric, 2)
            ELSE NULL::numeric
        END AS puntaje_normalizado,
    f.comentario
   FROM fact_respuestas f
     LEFT JOIN vw_dim_pais p ON f.pais = p.pais
     LEFT JOIN vw_dim_unidad_negocio u ON f.unidad_negocio = u.unidad_negocio;

ALTER TABLE public.vw_fact_respuestas
    OWNER TO postgres;

GRANT SELECT ON TABLE public.vw_fact_respuestas TO phipoc;
GRANT ALL ON TABLE public.vw_fact_respuestas TO postgres;

