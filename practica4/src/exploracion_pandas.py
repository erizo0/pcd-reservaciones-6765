import json
import os
import pandas as pd

TEMA = "Reservaciones"
SEED = "6765"
PAREJA = "Cruz González Erick Miguel y Escamilla Camarillo Ricardo"
COL_CATEGORICA = "destino"
COL_NUMERICA_1 = "precio_noche"
CLAVES_P2 = ["estadisticas_numerica_1", "promedio"]
PATRON_EMAIL = r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$"
PATRON_TELEFONO = r"^\d{2}-\d{4}-\d{4}$"
CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(CARPETA_SRC))
RUTA_CSV = r"C:/Users/Laptop/Documents/ESCOM/Tercer semestre/p_ex_pcd/reservaciones-ruido_100000.csv"                                         
RUTA_P2 = r"C:/Users/Laptop/Documents/ESCOM/Tercer semestre/p_ex_pcd/analisis_python.json"                             
RUTA_SALIDA = r"C:/Users/Laptop/Documents/ESCOM/Tercer semestre/p_ex_pcd/exploracion.json"                                      

def cargar_datos(ruta):
    df = pd.read_csv(ruta, sep="|")
    return df
def contar_faltantes(df):
    por_columna = {}
    for col in df.columns:
        por_columna[col] = int(df[col].isna().sum())

    total = int(df.isna().sum().sum())
    print("faltantes: total =", total, "| suma por columna =", sum(por_columna.values()),
          "<- tienen que ser iguales")
    return {"total": total, "por_columna": por_columna}
def contar_duplicados(df):
    n_filas = int(df.duplicated().sum())
    n_ids = int(df["id"].duplicated().sum())
    porcentaje = round(n_filas / len(df) * 100, 2)

    print("duplicados: filas identicas =", n_filas, "| ids repetidos =", n_ids)
    if n_filas != n_ids:
        print("  OJO: no coinciden, hay filas con el mismo id y datos distintos"
              " (decirlo en el README)")
        repetidos = df["id"].duplicated(keep=False)
        print(df.loc[repetidos].sort_values("id").head(6).to_string(index=False))
    return {"n_filas_duplicadas": n_filas, "porcentaje": porcentaje}
def agrupar_por_categoria(df, col_cat, col_num):
    trabajo = df.copy()
    trabajo["numerica"] = pd.to_numeric(trabajo[col_num], errors="coerce")

    promedios = trabajo.groupby(col_cat)["numerica"].mean()
    tamanos = trabajo.groupby(col_cat).size()

    tabla = {}
    for categoria, valor in promedios.items():
        if pd.isna(valor):
            tabla[categoria] = None
        else:
            tabla[categoria] = round(float(valor), 2)

    cat_alta = promedios.idxmax()
    cat_baja = promedios.idxmin()

    print("categorias distintas en", col_cat, ":", len(promedios))
    print("  mas alta :", repr(cat_alta), round(float(promedios.max()), 2),
          "| filas del grupo:", int(tamanos[cat_alta]), "(escribirlo en el README)")
    print("  mas baja :", repr(cat_baja), round(float(promedios.min()), 2),
          "| filas del grupo:", int(tamanos[cat_baja]))
    print("  grupos con menos de 30 filas:", int((tamanos < 30).sum()))

    return {
        "columna": col_cat,
        "promedio_numerica_1_por_categoria": tabla,
        "categoria_promedio_mas_alto": {
            "valor": cat_alta,
            "promedio": round(float(promedios.max()), 2),
        },
        "categoria_promedio_mas_bajo": {
            "valor": cat_baja,
            "promedio": round(float(promedios.min()), 2),
        },
    }
def validar_con_patron(serie, patron):
    hay = serie.notna()
    valido = serie.str.fullmatch(patron, na=False)

    total = int(hay.sum())
    validos = int((valido & hay).sum())
    invalidos = int((~valido & hay).sum())
    ejemplos = serie[~valido & hay].head(5).tolist()

    print(serie.name, ": validos + invalidos =", validos + invalidos,
          "| total_no_nulos =", total, "<- tienen que ser iguales")
    return {
        "patron_usado": patron,
        "total_no_nulos": total,
        "validos": validos,
        "invalidos": invalidos,
        "porcentaje_invalidos": round(invalidos / total * 100, 2),
        "ejemplos_invalidos": ejemplos,
    }
def comparar_con_p2(df, col_num, ruta_p2, claves_p2):
    promedio_p4 = round(float(pd.to_numeric(df[col_num], errors="coerce").mean()), 2)

    with open(ruta_p2, "r", encoding="utf-8") as f:
        datos_p2 = json.load(f)
    promedio_p2 = datos_p2
    for llave in claves_p2:
        promedio_p2 = promedio_p2[llave]
    promedio_p2 = round(float(promedio_p2), 2)

    diferencia = round(promedio_p4 - promedio_p2, 2)

    if diferencia == 0.0:
        nota = ("Coinciden: la P2 (Python puro) y la P4 (pandas) aplican el mismo criterio "
                "al mismo archivo, asi que pandas no cambio ningun numero, solo la cantidad "
                "de codigo.")
    else:
        nota = ("No coinciden (diferencia " + str(diferencia) + "). Una de las dos esta mal: "
                "revisar si en la P2 se filtraron los negativos o si pandas esta leyendo la "
                "columna como texto.")

    print("P2 =", promedio_p2, "| P4 =", promedio_p4, "| diferencia =", diferencia)
    return {
        "promedio_numerica_1_p2_python": promedio_p2,
        "promedio_numerica_1_p4_pandas": promedio_p4,
        "diferencia": diferencia,
        "nota": nota,
    }
def generar_exploracion(ruta_csv, ruta_p2, ruta_salida):
    df = cargar_datos(ruta_csv)
    print("forma:", df.shape)
    print("dtypes:")
    print(df.dtypes.astype(str).to_string())

    reporte = {
        "archivo": TEMA + "-ruido.csv",
        "pareja": PAREJA,
        "seed": SEED,
        "dimensiones": {"filas": int(df.shape[0]), "columnas": int(df.shape[1])},
        "valores_faltantes": contar_faltantes(df),
        "duplicados": contar_duplicados(df),
        "agrupacion_por_categoria": agrupar_por_categoria(df, COL_CATEGORICA, COL_NUMERICA_1),
        "validacion_email": validar_con_patron(df["email"], PATRON_EMAIL),
        "validacion_telefono": validar_con_patron(df["telefono"], PATRON_TELEFONO),
        "comparacion_con_p2": comparar_con_p2(df, COL_NUMERICA_1, ruta_p2, CLAVES_P2),
    }

    with open(ruta_salida, "w", encoding="utf-8") as f:
        json.dump(reporte, f, indent=2, ensure_ascii=False)

    print("Exploracion generada en:", ruta_salida)


generar_exploracion(RUTA_CSV, RUTA_P2, RUTA_SALIDA)