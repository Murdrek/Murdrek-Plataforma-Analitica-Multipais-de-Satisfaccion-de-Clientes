-- Table: public.dim_seguridad_rls

-- DROP TABLE IF EXISTS public.dim_seguridad_rls;

CREATE TABLE IF NOT EXISTS public.dim_seguridad_rls
(
    id_regla serial NOT NULL,
    email_usuario character varying(120) COLLATE pg_catalog."default" NOT NULL,
    pais character varying(50) COLLATE pg_catalog."default" NOT NULL,
    unidad_negocio character varying(80) COLLATE pg_catalog."default" NOT NULL,
    CONSTRAINT dim_seguridad_rls_pkey PRIMARY KEY (id_regla)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.dim_seguridad_rls
    OWNER to postgres;

REVOKE ALL ON TABLE public.dim_seguridad_rls FROM phipoc;

GRANT SELECT ON TABLE public.dim_seguridad_rls TO phipoc;

GRANT ALL ON TABLE public.dim_seguridad_rls TO postgres;