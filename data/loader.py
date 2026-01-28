import pandas as pd
from .validator import validate_excel, REQUIRED_SHEET


def load_excel(path):
    try:
        excel = pd.ExcelFile(path)
    except Exception as e:
        raise ValueError(f"No s'ha pogut obrir el fitxer Excel: {e}")

    if REQUIRED_SHEET not in excel.sheet_names:
        raise ValueError(
            f"El fitxer no conté el full requerit: '{REQUIRED_SHEET}'. "
            f"Fulls disponibles: {', '.join(excel.sheet_names)}"
        )

    df = excel.parse(REQUIRED_SHEET)
    validate_excel(df, REQUIRED_SHEET)
    return df
