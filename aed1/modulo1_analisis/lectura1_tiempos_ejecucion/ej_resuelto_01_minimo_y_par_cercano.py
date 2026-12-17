"""
AED I - MODULO 1 - Lectura 1: Algoritmos y tiempos de ejecución 
Ejercicio resuelto 01: mínimo de una matriz y par de punto más cercano.

Complejidad:
    - minimo_matriz: O(N), lineal
    - par_mas_cercano: O(N^2), cuadrático (fuerza bruta)
"""


# ENUNCIADO:
# Programar el mínimo de una matriz y el par de puntos más cercanos. Contar las operaciones que ahce cada uno
# y medir cómo crece el tiempo de ejecución.


import math   # funciones matemáticas (math.dist, math.inf)
import random # número aleatorios
import time   # medir tiempos

def minimo_matriz(matriz):
    """Devuelve el menor valor de la matriz y cuántas comparaciones hizo."""
    minimo = matriz[0][0]              # paso 1: guardo el primer elemento
    comparaciones = 0
    for fila in matriz:                # recorro cada fila...
        for valor in fila:             # ... y cada valor de esa fila
            comparaciones += 1
            if valor < minimo:         # paso 2: si encuentro uno menor, lo guardo
                minimo = valor
    return minimo, comparaciones

def par_mas_cercano(puntos):
    """Fuerza bruta: prueba todos los pares de puntos"""
    n = len(puntos)
    mejor_dist = math.inf          # infinito: cualquier distancia va a ser menor
    mejor_par = None
    pares = 0
    for i in range(n):
        for j in range(i + 1, n):        # j empieza en i+1: no repito paraes ni comparo un punto consigo mismo
            pares += 1
            d = math.dist(puntos[i], puntos[j])   # distancia euclídea
            if d < mejor_dist:
                mejor_dist = d
                mejor_par = (puntos[i], puntos[j])
    return mejor_par, mejor_dist, pares

if __name__ == "__main__":

    # --- Prueba 1: temperaturas de una cámara térmica (°C) ---
    temps = [[82.5, 79.1, 85.0],
            [77.3, 74.8, 80.2],
            [90.4, 88.7, 76.9]]
    print(minimo_matriz(temps))      # (74.8, 9) -> 9 elementos, 9 comparaciones: lineal

