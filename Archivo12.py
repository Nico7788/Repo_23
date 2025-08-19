import numpy as np

mu = 4
lan = 10
esp = np.array([i for i in range (0,11)])

mat= np.zeros((len(esp),len(esp)))


for i in range(len(esp)):
    if i < 9 :
        mat[i, i + 1] = mu  # Tasa de aumento si el estado es <= 0
    if i > 0 and i >= 0:
        mat[i, i - 1] = lan * 3  # Tasa de disminución si el estado es >= 0
    mat[i, i] = -sum(mat[i])  # Asegurar que cada fila sume cero

mat 