import os

def renombrar_archivos(carpeta):
    if not os.path.isdir(carpeta):
        print("La ruta especificada no es válida.")
        return

    archivos = [f for f in os.listdir(carpeta) if os.path.isfile(os.path.join(carpeta, f))]
    
    archivos.sort()  # Opcional: ordena alfabéticamente antes de renombrar
    contador = 1

    for archivo in archivos:
        ruta_actual = os.path.join(carpeta, archivo)
        _, extension = os.path.splitext(archivo)

        nuevo_nombre = f"img-gallery-{contador}{extension.lower()}"
        ruta_nueva = os.path.join(carpeta, nuevo_nombre)

        # Evita sobrescribir si el nombre ya existe
        while os.path.exists(ruta_nueva):
            contador += 1
            nuevo_nombre = f"img-gallery-{contador}{extension.lower()}"
            ruta_nueva = os.path.join(carpeta, nuevo_nombre)

        os.rename(ruta_actual, ruta_nueva)
        print(f"[OK] {archivo} -> {nuevo_nombre}")
        contador += 1

# Uso
if __name__ == "__main__":
    carpeta = input("Ingresa la ruta de la carpeta a renombrar: ").strip()
    renombrar_archivos(carpeta)