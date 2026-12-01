# Actividad C: multiplicar 100 matrices aleatorias entre sí con numpy.dot.
# Interpretación: se multiplica cada matriz por todas las siguientes, todos los pares (i, j) con i < j -> 4950 productos.
import time
from itertools import combinations

import numpy as np
from tqdm import tqdm

N_MATRICES = 100
TAM = 100  # tamaño elegido por nosotros

# Semilla fija para que los resultados sean reproducibles
rng = np.random.default_rng(42)
matrices = [rng.random((TAM, TAM)) for _ in range(N_MATRICES)]
# Lista de todos los pares (i, j) con i < j
pares = list(combinations(range(N_MATRICES), 2))  # (0,1), (0,2), ..., (98,99)

t0 = time.perf_counter()

suma_total = 0.0
# tqdm muestra la barra de progreso mientras se recorren los pares
for i, j in tqdm(pares, desc="Multiplicando matrices"):
    producto = np.dot(matrices[i], matrices[j])
    suma_total += producto.sum()  # evita guardar los 4950 resultados

t1 = time.perf_counter()

print(f"Productos realizados: {len(pares)}")
print(f"Suma de control: {suma_total:.2f}")
print(f"Tiempo: {t1 - t0:.3f} segundos")

# la suma de control, es el número para comprobar que el programa no está calculando. 