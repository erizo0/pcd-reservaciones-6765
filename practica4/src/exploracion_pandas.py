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