# src/suma_concurrente.py
import random
import threading
import time

def sumar_segmento(lista, inicio, fin, resultados_parciales, indice):
    """Calcula la suma de un segmento de la lista y guarda el resultado"""
    suma_parcial = sum(lista[inicio:fin])
    resultados_parciales[indice] = suma_parcial

def suma_concurrente(N, n_threads):
    """Realiza la suma concurrente de una lista y mide el tiempo de ejecución"""
    # Validación
    if N % n_threads != 0:
        raise ValueError(f"N ({N}) debe ser múltiplo de n_threads ({n_threads})")
    
    # Generar lista de números aleatorios
    lista = [random.randint(1, 1000) for _ in range(N)]
    
    # Calcular tamaño del segmento
    segmento_size = N // n_threads
    
    # Inicializar lista para resultados parciales
    resultados_parciales = [0] * n_threads
    threads = []

    # Iniciar medición del tiempo
    inicio_tiempo = time.perf_counter()

    # Crear y iniciar hilos
    for i in range(n_threads):
        inicio = i * segmento_size
        fin = inicio + segmento_size
        thread = threading.Thread(
            target=sumar_segmento,
            args=(lista, inicio, fin, resultados_parciales, i)
        )
        threads.append(thread)
        thread.start()

    # Esperar a que todos los hilos terminen
    for thread in threads:
        thread.join()

    # Calcular suma total
    suma_total = sum(resultados_parciales)
    
    # Finalizar medición del tiempo
    fin_tiempo = time.perf_counter()
    tiempo_ejecucion = fin_tiempo - inicio_tiempo

    # Verificación con suma nativa
    suma_nativa = sum(lista)

    return {
        'suma_total': suma_total,
        'tiempo_ejecucion': tiempo_ejecucion,
        'suma_nativa': suma_nativa,
        'coinciden': suma_total == suma_nativa,
        'lista_original': lista,
        'resultados_parciales': resultados_parciales
    }