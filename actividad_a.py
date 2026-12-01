# Actividad A: color RGB más frecuente y reemplazo del top 10 por azul.

import time
import numpy as np
from PIL import Image  # solo para leer/guardar el PNG; el análisis es todo NumPy

t0 = time.perf_counter()

# Cargamos imagen como array (alto, ancho, 3) y la aplanamos a (n_píxeles, 3).
img = np.array(Image.open("data/cria-leopardo-nieves.png").convert("RGB"))
alto, ancho, _ = img.shape
pixeles = img.reshape(-1, 3)

#  Codificar cada color como un entero único ---
codigos = (
    (pixeles[:, 0].astype(np.uint32) << 16)
    | (pixeles[:, 1].astype(np.uint32) << 8)
    | pixeles[:, 2].astype(np.uint32)
)

# Cada color (R, G, B) se convierte en un único entero: así contar colores.
valores, cuentas = np.unique(codigos, return_counts=True)
orden = np.argsort(cuentas)[::-1]          # de mayor a menor frecuencia
top_codigos = valores[orden[:10]]
top_cuentas = cuentas[orden[:10]]

# Comprobación: cuántos colores hay y si existen empates en las frecuencias.
print("Colores distintos en la imagen:", len(valores))
print("Frecuencias de los 15 primeros:", cuentas[orden[:15]])

def a_rgb(c):
    return (int((c >> 16) & 255), int((c >> 8) & 255), int(c & 255))
# Resultado 1: el color más frecuente((hay empate, sale el primero que devuelve NumPy)
print("Color RGB más frecuente:", a_rgb(top_codigos[0]), "->", top_cuentas[0], "píxeles")
print("\nTop 10:")
for c, n in zip(top_codigos, top_cuentas):
    print(f"  {a_rgb(c)}  {n} píxeles")

# Resultado 2: máscara con los píxeles cuyo color está en el top 10. Azul (0,0,255).
mascara = np.isin(codigos, top_codigos)
resultado = pixeles.copy()
resultado[mascara] = [0, 0, 255]
resultado = resultado.reshape(alto, ancho, 3).astype(np.uint8)

Image.fromarray(resultado).save("data/cria-leopardo-azul.png")

# --- Tiempo ---
t1 = time.perf_counter()
print(f"\nTiempo de ejecución: {t1 - t0:.3f} segundos")