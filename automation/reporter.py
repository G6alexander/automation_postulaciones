import pandas as pd
import os

def generate_report(df, output_path="output/reporte_final.xlsx"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_excel(output_path, index=False)
    print(f"Reporte generado en: {output_path}")
