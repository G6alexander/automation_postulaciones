import mysql.connector

def save_data(df):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="AyEDgrupo6",
        database="automatizacion_postulaciones"

    )

    cursor = connection.cursor()

    for _, row in df.iterrows():
        cursor.execute(
            """
            INSERT INTO postulaciones 
            (empresa, puesto, fecha_postulacion, estado, clasificacion)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                row["empresa"],
                row["puesto"],
                row["fecha_postulacion"],
                row["estado"],
                row["clasificacion"]
            )
        )

    connection.commit()
    cursor.close()
    connection.close()

    print("Datos guardados en MySQL correctamente")
