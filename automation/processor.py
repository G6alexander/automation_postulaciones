import pandas as pd
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def process_excel(path):
    logger.info("Leyendo archivo Excel")

    df = pd.read_excel(path)

    # Normalizar columnas
    df.columns = df.columns.str.strip().str.lower()

    # Validar columna fecha
    if "fecha_postulacion" not in df.columns:
        raise ValueError("No se encontró la columna 'fecha_postulacion' en el Excel")

    # Convertir fecha
    df["fecha_postulacion"] = pd.to_datetime(
        df["fecha_postulacion"],
        format="%d/%m/%Y",
        errors="coerce"
    )

    df["dias_sin_respuesta"] = (
        datetime.now() - df["fecha_postulacion"]
    ).dt.days

    logger.info("Fechas procesadas correctamente")
    return df
