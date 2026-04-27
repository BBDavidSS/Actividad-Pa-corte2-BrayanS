import threading
import multiprocessing
import time
def tarea(n):
    """Ejemplo de operación intensiva en CPU."""
    suma = 0
    for i in range(10**8):
        suma += i**2
    return suma

def medir_tiempo(funcion, etiqueta):

    """Mide el tiempo de ejecución de una función."""
    inicio = time.time()
    funcion()
    fin = time.time()
    print(f"{etiqueta} finalizó en {fin - inicio:.2f} segundos")
    
def secuencial():

    """Ejecución lineal de dos tareas."""
    tarea(1)
    tarea(2)

def concurrente():

    """Ejecución concurrente mediante hilos (threading)."""
    t1 = threading.Thread(target=tarea, args=(1,))
    t2 = threading.Thread(target=tarea, args=(2,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()

def paralelo():

    """Ejecución paralela mediante procesos (multiprocessing)."""
    p1 = multiprocessing.Process(target=tarea, args=(1,))
    p2 = multiprocessing.Process(target=tarea, args=(2,))
    p1.start(); p2.start()
    p1.join();  p2.join()


if __name__ == "__main__":
    medir_tiempo(secuencial, "Ejecución secuencial")
    medir_tiempo(concurrente, "Concurrencia (threading)")
    medir_tiempo(paralelo, "Paralelismo (multiprocessing)")
