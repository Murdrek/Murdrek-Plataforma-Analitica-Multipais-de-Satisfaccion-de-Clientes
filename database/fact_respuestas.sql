-- Table: public.fact_respuestas

-- DROP TABLE IF EXISTS public.fact_respuestas;

CREATE TABLE IF NOT EXISTS public.fact_respuestas
(
    id_respuesta bigint,
    fecha_respuesta timestamp without time zone,
    unidad_negocio text COLLATE pg_catalog."default",
    pais text COLLATE pg_catalog."default",
    idioma_preferido text COLLATE pg_catalog."default",
    escala_origen text COLLATE pg_catalog."default",
    nota_satisfaccion bigint,
    comentario text COLLATE pg_catalog."default"
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.fact_respuestas
    OWNER to postgres;

REVOKE ALL ON TABLE public.fact_respuestas FROM phipoc;

GRANT SELECT ON TABLE public.fact_respuestas TO phipoc;

GRANT ALL ON TABLE public.fact_respuestas TO postgres;