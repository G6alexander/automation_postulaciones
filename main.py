from automation.processor import process_excel
from automation.classifier import classify_postulaciones
from automation.reporter import generate_report
from database.db_manager import save_data
from emails.email_sender import send_alert
from config import EXCEL_PATH
from logger_config import setup_logger


logger = setup_logger()


def run_automation():
    try:
        logger.info("Inicio del proceso de automatización")

        df = process_excel(EXCEL_PATH)
        logger.info("Archivo Excel procesado correctamente")

        df = classify_postulaciones(df)
        logger.info("Postulaciones clasificadas")

        save_data(df)
        logger.info("Datos guardados en MySQL")

        generate_report(df)
        logger.info("Reporte generado correctamente")

        pendientes = df[df["estado"] == "Sin respuesta"]["empresa"].tolist()

        if pendientes:
            send_alert("tucorreo@gmail.com", pendientes)
            logger.info("Correo de alerta enviado")

        logger.info("Proceso finalizado con éxito")

    except Exception as e:
        logger.error(f"Error durante la automatización: {e}")

if __name__ == "__main__":
    run_automation()
