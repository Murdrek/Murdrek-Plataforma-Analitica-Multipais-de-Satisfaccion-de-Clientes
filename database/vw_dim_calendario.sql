-- View: public.vw_dim_calendario

-- DROP VIEW public.vw_dim_calendario;

CREATE OR REPLACE VIEW public.vw_dim_calendario
 AS
 WITH rango AS (
         SELECT date_trunc('year'::text, min(fact_respuestas.fecha_respuesta))::date AS inicio,
            (date_trunc('year'::text, max(fact_respuestas.fecha_respuesta)) + '1 year -1 days'::interval)::date AS fin
           FROM fact_respuestas
        )
 SELECT d.d::date AS fecha,
    EXTRACT(year FROM d.d)::integer AS anio,
    'Q'::text || EXTRACT(quarter FROM d.d)::integer AS trimestre,
    EXTRACT(month FROM d.d)::integer AS mes_num,
    to_char(d.d, 'TMMonth'::text) AS mes_nombre,
    to_char(d.d, 'YYYY-MM'::text) AS anio_mes
   FROM rango,
    LATERAL generate_series(rango.inicio::timestamp with time zone, rango.fin::timestamp with time zone, '1 day'::interval) d(d);

ALTER TABLE public.vw_dim_calendario
    OWNER TO postgres;

GRANT SELECT ON TABLE public.vw_dim_calendario TO phipoc;
GRANT ALL ON TABLE public.vw_dim_calendario TO postgres;

