# logging_config.py
import logging
import os
from datetime import datetime

def configurar_logging():
    ruta_base = os.path.dirname(os.path.dirname(__file__))
    ruta_logs = os.path.join(ruta_base, "logs")

    os.makedirs(ruta_logs, exist_ok=True)

    nombre_archivo = datetime.now().strftime("log_%Y%m%d_%H%M%S.txt")
    ruta_completa = os.path.join(ruta_logs, nombre_archivo)

    logging.basicConfig(
        filename=ruta_completa,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    logging.info("=== INICIO DE EJECUCIÓN ===")