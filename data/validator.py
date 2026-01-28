REQUIRED_SHEET = "Dades"
REQUIRED_COLUMNS = {"Data", "Valor"}


def validate_excel(df, sheet_name):
    if sheet_name != REQUIRED_SHEET:
        raise ValueError("El full ha de dir-se 'Dades'")

    if not REQUIRED_COLUMNS.issubset(df.columns):
        raise ValueError(
            f"El full ha de contenir les columnes: {', '.join(REQUIRED_COLUMNS)}"
        )

    if df.isnull().any().any():
        raise ValueError("El full conté valors buits")

    return True
