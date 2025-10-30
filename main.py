# main.py
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.suma_concurrente import suma_concurrente
from src.experimentacion import ejecutar_experimento, guardar_resultados
import matplotlib.pyplot as plt
import json

def graficar_resultados(resultados, mostrar_valores=True):
    """Genera la gráfica de resultados"""
    n_hilos = [r['n_hilos'] for r in resultados]
    tiempos = [r['tiempo_promedio'] for r in resultados]
    
    N = resultados[0]['N'] if resultados else 0

    plt.figure(figsize=(12, 8))
    plt.plot(n_hilos, tiempos, 'bo-', linewidth=2, markersize=8, label='Tiempo promedio')
    
    # Añadir barras de error (rango min-max)
    for i, r in enumerate(resultados):
        plt.plot([r['n_hilos'], r['n_hilos']], 
                [r['tiempo_min'], r['tiempo_max']], 
                'r-', alpha=0.5, linewidth=1)
    
    plt.xlabel('Número de Hilos (n)', fontsize=12)
    plt.ylabel('Tiempo de Ejecución Promedio (segundos)', fontsize=12)
    plt.title(f'Rendimiento de la Suma Concurrente\n(N = {N:,} elementos)', fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xticks(n_hilos)
    plt.legend()
    
    if mostrar_valores:
        for i, (n, t) in enumerate(zip(n_hilos, tiempos)):
            plt.annotate(f'{t:.4f}s', (n, t), textcoords="offset points", 
                        xytext=(0,10), ha='center', fontsize=9)
    
    plt.tight_layout()
    
    # Guardar gráfica
    os.makedirs('results/graficas', exist_ok=True)
    plt.savefig('results/graficas/rendimiento_suma_concurrente.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    """Función principal"""
    print("=== TAREA 1 - SUMA CONCURRENTE CON HILOS ===\n")
    
    while True:
        print("1. Ejecutar suma concurrente individual")
        print("2. Ejecutar experimentación completa")
        print("3. Cargar y mostrar resultados previos")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == '1':
            # Parte 1: Suma concurrente individual
            try:
                N = int(input("Ingrese el tamaño de la lista (N): "))
                n_threads = int(input("Ingrese el número de hilos (n): "))

                resultado = suma_concurrente(N, n_threads)

                print(f"\n--- Resultados ---")
                print(f"Suma total (con hilos): {resultado['suma_total']}")
                print(f"Suma nativa (verificación): {resultado['suma_nativa']}")
                print(f"Tiempo de ejecución: {resultado['tiempo_ejecucion']:.6f} segundos")
                print(f"¿Coinciden las sumas? {resultado['coinciden']}")
                print(f"Resultados parciales: {resultado['resultados_parciales']}")

            except ValueError as e:
                print(f"Error: {e}")
                
        elif opcion == '2':
            # Parte 2: Experimentación
            print("\n=== EXPERIMENTACIÓN ===")
            try:
                N = int(input("Tamaño de lista (Enter para 1,000,000): ") or "1000000")
                repeticiones = int(input("Número de repeticiones (Enter para 5): ") or "5")
                
                hilos_input = input("Hilos a probar (separados por coma, Enter para 1,2,4,8,16): ")
                if hilos_input:
                    hilos_a_probar = [int(x.strip()) for x in hilos_input.split(',')]
                else:
                    hilos_a_probar = [1, 2, 4, 8, 16]
                
                resultados = ejecutar_experimento(N, hilos_a_probar, repeticiones)
                
                # Guardar resultados
                os.makedirs('results/datos', exist_ok=True)
                guardar_resultados(resultados, 'results/datos/resultados_experimento.json')
                
                # Generar gráfica
                graficar_resultados(resultados)
                
                # Análisis
                realizar_analisis(resultados)
                
            except ValueError as e:
                print(f"Error en los parámetros: {e}")
                
        elif opcion == '3':
            # Cargar resultados previos
            try:
                with open('results/datos/resultados_experimento.json', 'r') as f:
                    resultados = json.load(f)
                graficar_resultados(resultados)
                realizar_analisis(resultados)
            except FileNotFoundError:
                print("No se encontraron resultados previos. Ejecute la experimentación primero.")
                
        elif opcion == '4':
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

def realizar_analisis(resultados):
    """Realiza el análisis de los resultados"""
    print("\n=== ANÁLISIS DE RESULTADOS ===")
    
    # Encontrar el mejor resultado
    mejor_resultado = min(resultados, key=lambda x: x['tiempo_promedio'])
    
    print("1. ¿Aumentar el número de hilos siempre reduce el tiempo de ejecución?")
    print("   No necesariamente. Se observa que:")
    
    tiempos = [r['tiempo_promedio'] for r in resultados]
    if len(tiempos) > 1:
        mejoras = all(tiempos[i] >= tiempos[i+1] for i in range(len(tiempos)-1))
        if mejoras:
            print("   - En este experimento, aumentar hilos siempre mejoró el rendimiento")
        else:
            print("   - En este experimento, hubo puntos donde más hilos empeoraron el rendimiento")
    
    print(f"\n2. ¿Cuál es el número óptimo de hilos para esta tarea?")
    print(f"   El número óptimo es {mejor_resultado['n_hilos']} hilos")
    print(f"   con un tiempo de {mejor_resultado['tiempo_promedio']:.6f} segundos")
    
    print(f"\n3. Speedup vs 1 hilo:")
    tiempo_base = next(r['tiempo_promedio'] for r in resultados if r['n_hilos'] == 1)
    for r in resultados:
        if r['n_hilos'] > 1:
            speedup = tiempo_base / r['tiempo_promedio']
            print(f"   {r['n_hilos']} hilos: {speedup:.2f}x más rápido que 1 hilo")
    
    print("\n4. Factores que limitan el rendimiento:")
    print("   - Global Interpreter Lock (GIL) de Python")
    print("   - Sobrecarga de creación y gestión de hilos")
    print("   - Competencia por recursos del CPU")
    print("   - Límites físicos del hardware")

if __name__ == "__main__":
    main()