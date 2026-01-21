def classify_postulaciones(df):
    df["estado"] = df["estado"].fillna("PENDIENTE")

    df.loc[df["estado"].str.contains("rechaz", case=False), "clasificacion"] = "RECHAZADA"
    df.loc[df["estado"].str.contains("acept", case=False), "clasificacion"] = "ACEPTADA"
    df["clasificacion"] = df["clasificacion"].fillna("EN PROCESO")

    return df

