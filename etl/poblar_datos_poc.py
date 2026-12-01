"""
Pipeline ETL de Generación y Homologación de Datos Sintéticos (PoC)
Proyecto: Plataforma Analítica Multipaís de Satisfacción y Lealtad (CSAT & NPS)
Autor: Elherian (https://elherian.cl)

Descripción:
Genera un dataset representativo de 550 encuestas multipaís (2023–2026) con escalas
heterogéneas (1-7 y 0-10), aplica la lógica de homologación porcentual (0-100%) y
puebla las tablas físicas en PostgreSQL (fact_respuestas y dim_seguridad_rls).
"""

import os
import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

# Semilla fija para reproducibilidad de indicadores en la PoC
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

# Parámetros de conexión (configurables vía variables de entorno)
DB_CONFIG = {
    "host": os.getenv("PG_HOST", "localhost"),
    "port": os.getenv("PG_PORT", "5432"),
    "dbname": os.getenv("PG_DB", "csat_nps_poc"),
    "user": os.getenv("PG_USER", "postgres"),
    "password": os.getenv("PG_PASSWORD", "postgres"),
}

PAISES = [
    {"id_pais": 1, "pais": "Chile", "escala_default": "1-7", "idioma": "ES"},
    {"id_pais": 2, "pais": "Perú", "escala_default": "0-10", "idioma": "ES"},
    {"id_pais": 3, "pais": "Brasil", "escala_default": "0-10", "idioma": "EN"},
]

UNIDADES = [
    {"id_unidad": 1, "unidad_negocio": "Unidad Energía"},
    {"id_unidad": 2, "unidad_negocio": "Unidad Minería"},
    {"id_unidad": 3, "unidad_negocio": "Unidad Servicios"},
]

COMENTARIOS_MUESTRA = [
    "Excelente tiempo de respuesta en terreno y soporte técnico.",
    "Falta mayor visibilidad en los reportes de avance semanal.",
    "Servicio estable, aunque la facturación requiere agilizarse.",
    "Muy conforme con la continuidad operacional del equipo.",
    "Se requiere mejorar la comunicación preventiva ante mantenciones.",
]


def normalizar_puntaje(nota: float, escala: str) -> float:
    """Homologa escalas históricas (1-7 y 0-10) a un porcentaje unificado (0-100%)."""
    if escala == "1-7":
        return round(((nota - 1.0) / 6.0) * 100.0, 2)
    if escala == "0-10":
        return round((nota / 10.0) * 100.0, 2)
    raise ValueError(f"Escala no soportada: {escala}")


def generar_respuestas(n_registros: int = 550) -> pd.DataFrame:
    """Construye el DataFrame de respuestas sintéticas multipaís (2023-2026)."""
    fecha_inicio = datetime(2023, 1, 1)
    fecha_fin = datetime(2026, 8, 31)
    dias_totales = (fecha_fin - fecha_inicio).days

    registros = []
    for idx in range(1, n_registros + 1):
        pais_cfg = random.choice(PAISES)
        unidad_cfg = random.choice(UNIDADES)
        fecha_encuesta = (fecha_inicio + timedelta(days=random.randint(0, dias_totales))).date()

        # Simula coexistencia histórica de escalas 1-7 y 0-10
        escala = pais_cfg["escala_default"] if fecha_encuesta.year >= 2025 else random.choice(["1-7", "0-10"])

        if escala == "1-7":
            nota = int(np.random.choice([1, 2, 3, 4, 5, 6, 7], p=[0.08, 0.10, 0.14, 0.18, 0.22, 0.16, 0.12]))
        else:
            nota = int(np.random.choice(range(0, 11), p=[0.06, 0.06, 0.08, 0.09, 0.10, 0.12, 0.13, 0.12, 0.10, 0.08, 0.06]))

        registros.append({
            "id_respuesta": idx,
            "fecha": fecha_encuesta,
            "id_pais": pais_cfg["id_pais"],
            "id_unidad": unidad_cfg["id_unidad"],
            "escala_origen": escala,
            "nota_satisfaccion": nota,
            "puntaje_normalizado": normalizar_puntaje(nota, escala),
            "idioma_preferido": pais_cfg["idioma"],
            "comentario": random.choice(COMENTARIOS_MUESTRA),
        })

    return pd.DataFrame(registros)


def generar_matriz_rls() -> list[tuple]:
    """Define perfiles demostrativos para gobierno dinámico Row-Level Security (RLS)."""
    return [
        ("direccion.regional@elherian.cl", "Chile", "Unidad Energía"),
        ("direccion.regional@elherian.cl", "Chile", "Unidad Minería"),
        ("direccion.regional@elherian.cl", "Chile", "Unidad Servicios"),
        ("direccion.regional@elherian.cl", "Perú", "Unidad Energía"),
        ("direccion.regional@elherian.cl", "Perú", "Unidad Minería"),
        ("direccion.regional@elherian.cl", "Perú", "Unidad Servicios"),
        ("direccion.regional@elherian.cl", "Brasil", "Unidad Energía"),
        ("direccion.regional@elherian.cl", "Brasil", "Unidad Minería"),
        ("direccion.regional@elherian.cl", "Brasil", "Unidad Servicios"),
        ("gerencia.chile@elherian.cl", "Chile", "Unidad Servicios"),
        ("operaciones.peru@elherian.cl", "Perú", "Unidad Minería"),
    ]


def cargar_postgresql(df_respuestas: pd.DataFrame, reglas_rls: list[tuple]) -> None:
    """Inserta los registros homologados y las reglas RLS en PostgreSQL."""
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE public.fact_respuestas RESTART IDENTITY CASCADE;")
            cur.execute("TRUNCATE TABLE public.dim_seguridad_rls RESTART IDENTITY CASCADE;")

            sql_fact = """
                INSERT INTO public.fact_respuestas (
                    fecha, id_pais, id_unidad, escala_origen,
                    nota_satisfaccion, puntaje_normalizado, idioma_preferido, comentario
                ) VALUES %s
            """
            valores_fact = [
                (
                    row.fecha, row.id_pais, row.id_unidad, row.escala_origen,
                    row.nota_satisfaccion, row.puntaje_normalizado, row.idioma_preferido, row.comentario
                )
                for row in df_respuestas.itertuples(index=False)
            ]
            execute_values(cur, sql_fact, valores_fact)

            sql_rls = """
                INSERT INTO public.dim_seguridad_rls (email_usuario, pais, unidad_negocio)
                VALUES %s
            """
            execute_values(cur, sql_rls, reglas_rls)

        conn.commit()
        print(f"[OK] Carga completada: {len(df_respuestas)} encuestas y {len(reglas_rls)} reglas RLS insertadas.")
    finally:
        conn.close()


if __name__ == "__main__":
    df_datos = generar_respuestas(n_registros=550)
    # Respaldo local en CSV para inspección rápida sin base de datos
    df_datos.to_csv("dataset_encuestas_homologadas.csv", index=False, encoding="utf-8-sig")
    print("[OK] Respaldo CSV generado: dataset_encuestas_homologadas.csv")

    # Descomentar la siguiente línea cuando PostgreSQL esté activo:
    # cargar_postgresql(df_datos, generar_matriz_rls())