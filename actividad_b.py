# Actividad B: recortar y redondear los cierres.

# numpy.clip(a, min, max): limita los valores a un rango.
# numpy.rint(a): redondea cada elemento al entero más cercano (devuelve float).
import numpy as np

# Leer los valores (saltando la cabecera "cierre")
cierres = np.loadtxt("data/cierres.csv", skiprows=1)

# 1) Recortar al rango [95.0, 105.0]
recortados = np.clip(cierres, 95.0, 105.0)

# 2) Redondear a céntimos (2 decimales)
aceptables = np.rint(recortados * 100) / 100

# Guardar el resultado con cabecera y 2 decimales
np.savetxt("data/cierre_aceptable.csv", aceptables,
           header="cierre", comments="", fmt="%.2f")

print("Original:  ", cierres)
print("Aceptable: ", aceptables)
