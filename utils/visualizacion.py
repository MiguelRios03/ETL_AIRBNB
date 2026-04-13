import pandas as pd

def mostrar_comparacion(nombre: str, df_before: pd.DataFrame, df_after: pd.DataFrame, n: int = 5):
    """
    Método para comparar visualmente un DataFrame antes y después de la transformación.
    Diseñado para debugging y validación del ETL.
    """

    print("\n" + "=" * 80)
    print(f" COMPARACIÓN ETL: {nombre.upper()}")
    print("=" * 80)

    # =========================
    # VALIDACIÓN DE DATA
    # =========================
    if df_before is None or df_after is None:
        print(" Uno de los DataFrames es None")
        return

    # =========================
    # 1. SHAPE
    # =========================
    print("\n CAMBIO DE DIMENSIONES")
    print(f"Antes:   {df_before.shape}")
    print(f"Después: {df_after.shape}")

    # =========================
    # 2. COLUMNAS NUEVAS / ELIMINADAS
    # =========================
    cols_before = set(df_before.columns)
    cols_after = set(df_after.columns)

    nuevas = cols_after - cols_before
    eliminadas = cols_before - cols_after

    print("\n CAMBIO DE COLUMNAS")

    if nuevas:
        print(" Nuevas columnas:")
        for c in sorted(nuevas):
            print(f"   - {c}")
    else:
        print(" No hay columnas nuevas")

    if eliminadas:
        print(" Columnas eliminadas:")
        for c in sorted(eliminadas):
            print(f"   - {c}")
    else:
        print(" No se eliminaron columnas")

    # =========================
    # 3. MÉTRICAS DE CALIDAD
    # =========================
    print("\n MÉTRICAS DE CALIDAD")

    try:
        print(f"Duplicados antes:   {df_before.duplicated().sum()}")
        print(f"Duplicados después:  {df_after.duplicated().sum()}")
    except Exception:
        print(" No se pudieron calcular duplicados (posibles listas/datos complejos)")

    try:
        print(f"Nulos antes:        {df_before.isnull().sum().sum()}")
        print(f"Nulos después:      {df_after.isnull().sum().sum()}")
    except Exception:
        print("No se pudieron calcular nulos")

    print("\n" + "=" * 80)