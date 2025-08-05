import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split

# ---------- FUNCIÓN PARA PREPROCESAR LOGS ----------
def procesar_logs():
    df = pd.read_csv("../data/logs_simulados.csv")

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Codificar la columna 'evento'
    encoder = LabelEncoder()
    df["evento_cod"] = encoder.fit_transform(df["evento"])

    # Dividir en entrenamiento y prueba
    train, test = train_test_split(df, test_size=0.2, random_state=42)

    return train, test


# ---------- FUNCIÓN PARA PREPROCESAR SECUENCIAS ----------
def procesar_secuencias():
    df = pd.read_csv("../data/secuencias_simuladas.csv")

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Codificar la columna 'accion'
    encoder = LabelEncoder()
    df["accion_cod"] = encoder.fit_transform(df["accion"])

    # Dividir en entrenamiento y prueba
    train, test = train_test_split(df, test_size=0.2, random_state=42)

    return train, test


# ---------- FUNCIÓN PARA PREPROCESAR PATRONES DE RED ----------
def procesar_patrones():
    df = pd.read_csv("../data/patrones_red.csv")

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Codificar columnas categóricas
    encoder_proto = LabelEncoder()
    encoder_etiqueta = LabelEncoder()
    df["protocolo_cod"] = encoder_proto.fit_transform(df["protocolo"])
    df["etiqueta_cod"] = encoder_etiqueta.fit_transform(df["etiqueta"])

    # Normalizar columnas numéricas
    scaler = MinMaxScaler()
    df[["tamano_paquete", "duracion", "bytes_totales"]] = scaler.fit_transform(
        df[["tamano_paquete", "duracion", "bytes_totales"]]
    )

    # Dividir en entrenamiento y prueba
    train, test = train_test_split(df, test_size=0.2, random_state=42)

    return train, test


# ---------- EJECUCIÓN PRINCIPAL ----------
if __name__ == "__main__":
    logs_train, logs_test = procesar_logs()
    sec_train, sec_test = procesar_secuencias()
    pat_train, pat_test = procesar_patrones()

    # Guardar archivos procesados
    logs_train.to_csv("../data/logs_train.csv", index=False)
    logs_test.to_csv("../data/logs_test.csv", index=False)

    sec_train.to_csv("../data/secuencias_train.csv", index=False)
    sec_test.to_csv("../data/secuencias_test.csv", index=False)

    pat_train.to_csv("../data/patrones_train.csv", index=False)
    pat_test.to_csv("../data/patrones_test.csv", index=False)

    print("✅ Archivos procesados y divididos en train/test en la carpeta data/")
