import os
from PIL import Image

def convertir_a_webp(carpeta_original):
    # Crear la ruta de la carpeta nueva
    carpeta_nueva = os.path.join(carpeta_original, 'nuevoFormato')
    os.makedirs(carpeta_nueva, exist_ok=True)

    # Extensiones comunes de imagen
    extensiones_validas = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')

    for nombre_archivo in os.listdir(carpeta_original):
        ruta_original = os.path.join(carpeta_original, nombre_archivo)

        # Verificar si es archivo y tiene extensión válida
        if os.path.isfile(ruta_original) and nombre_archivo.lower().endswith(extensiones_validas):
            try:
                with Image.open(ruta_original) as imagen:
                    # Convertir a modo RGB si es necesario
                    if imagen.mode in ("RGBA", "P"):
                        imagen = imagen.convert("RGB")

                    # Crear nuevo nombre con extensión .webp
                    nombre_sin_ext = os.path.splitext(nombre_archivo)[0]
                    ruta_nueva = os.path.join(carpeta_nueva, f"{nombre_sin_ext}.webp")

                    # Guardar la imagen en formato webp
                    imagen.save(ruta_nueva, format="WEBP")
                    print(f"[OK] Convertido: {nombre_archivo} -> {ruta_nueva}")
            except Exception as e:
                print(f"[ERROR] No se pudo convertir {nombre_archivo}: {e}")

# Ejemplo de uso
if __name__ == "__main__":
    carpeta = input("Ingresa la ruta de la carpeta con imágenes: ").strip()
    if os.path.isdir(carpeta):
        convertir_a_webp(carpeta)
    else:
        print("La ruta ingresada no es válida.")
