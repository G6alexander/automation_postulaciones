import smtplib
from email.mime.text import MIMEText

def send_alert(message):
    sender_email = "tu_correo@gmail.com"
    receiver_email = "tu_correo@gmail.com"
    password = "TU_PASSWORD_CORREO"

    msg = MIMEText(message)
    msg["Subject"] = "Alerta de Automatización de Postulaciones"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.send_message(msg)
        server.quit()
        print("Correo enviado correctamente")
    except Exception as e:
        print("Error enviando correo:", e)
