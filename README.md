# 📄 Automation Postulaciones – Sistema de Gestión Automatizada

### *Proyecto de Automatización de Procesos en Python*

![Banner](https://img.shields.io/badge/Automation-Postulaciones-red?style=for-the-badge)
![Estado](https://img.shields.io/badge/Estado-Prototipo%20Funcional-blue?style=for-the-badge)
![Lenguajes](https://img.shields.io/badge/Lenguajes-Python%20%7C%20MySQL-green?style=for-the-badge)
![Autor](https://img.shields.io/badge/Autor-Alejandro%20Savder-orange?style=for-the-badge)

---

## 📖 Descripción del Proyecto

Este proyecto automatiza la gestión de postulaciones enviadas a diferentes empresas.  
Permite leer un archivo Excel con las postulaciones, procesar las fechas, calcular los días sin respuesta, clasificar los estados, generar reportes y guardar los datos directamente en una base de datos MySQL.  

El objetivo es agilizar el seguimiento de postulaciones y facilitar la toma de decisiones basada en datos.

---

## 🚀 Características Principales

### 👤 Automatización de Datos
* Lectura de archivos Excel con postulaciones.
* Procesamiento de fechas y cálculo de días sin respuesta.
* Clasificación automática de postulaciones según su estado.
* Generación de reportes dinámicos.

### 🛠️ Integración Backend
* Guardado de datos en MySQL para persistencia.
* Alertas automáticas vía email (módulo en desarrollo).
* Registro de actividad detallado mediante `logging`.
* Arquitectura modular para fácil escalabilidad.

---

## 🧰 Tecnologías Utilizadas

* **Lenguaje:** Python 3.10+
* **Librerías:** pandas, openpyxl, mysql-connector-python.
* **Base de Datos:** MySQL.
* **Entorno:** Visual Studio Code & PowerShell.
* **Control de Versiones:** Git y GitHub.

---

## 📁 Estructura del Proyecto

```text
automation_postulaciones/
├── .venv/                 # Entorno virtual
├── automation/            # Procesamiento lógico
│   ├── __init__.py
│   ├── processor.py       # Lectura de Excel y cálculo de días
│   ├── classifier.py      # Clasificación de postulaciones
│   └── reporter.py        # Generación de reportes
├── database/              # Persistencia de datos
│   ├── __init__.py
│   └── db_manager.py      # Conexión y scripts de MySQL
├── emails/                # Notificaciones
│   ├── __init__.py
│   └── email_sender.py    # Módulo para envío de correos
├── logs/                  # Registro de ejecución
│   └── app.log            # Archivo de log generado
├── main.py                # Orquestador principal
├── logger_config.py       # Configuración del Logger
└── postulaciones.xlsx     # Data de entrada
