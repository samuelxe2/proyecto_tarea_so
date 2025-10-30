# src/experimentacion.py
import time
import json
from src.suma_concurrente import suma_concurrente

def ejecutar_experimento(N=10**6, hilos_a_probar=None, repeticiones=5):
    """Ejecuta el experimento con diferentes números de hilos"""
    if hilos_a_probar is None:
        hilos_a_probar = [1, 2, 4, 8, 16]
    
    resultados_experimento = []
    
    for n in hilos_a_probar:
        print(f"Probando con {n} hilos...")
        tiempos = []
        
        for repeticion in range(repeticiones):
            resultado = suma_concurrente(N, n)
            tiempos.append(resultado['tiempo_ejecucion'])
            print(f"  Repetición {repeticion + 1}: {tiempos[-1]:.6f}s")
        
        tiempo_promedio = sum(tiempos) / len(tiempos)
        tiempo_min = min(tiempos)
        tiempo_max = max(tiempos)
        
        resultados_experimento.append({
            'n_hilos': n,
            'tiempo_promedio': tiempo_promedio,
            'tiempo_min': tiempo_min,
            'tiempo_max': tiempo_max,
            'tiempos_individuales': tiempos,
            'N': N
        })
        
        print(f"Tiempo promedio para {n} hilos: {tiempo_promedio:.6f} segundos")
        print(f"Rango: {tiempo_min:.6f}s - {tiempo_max:.6f}s\n")
    
    return resultados_experimento

def guardar_resultados(resultados, archivo="resultados_experimento.json"):
    """Guarda los resultados en un archivo JSON"""
    with open(archivo, 'w') as f:
        json.dump(resultados, f, indent=2)

def cargar_resultados(archivo="resultados_experimento.json"):
    """Carga resultados desde un archivo JSON"""
    with open(archivo, 'r') as f:
        return json.load(f)