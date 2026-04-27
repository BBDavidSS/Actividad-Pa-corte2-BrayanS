import multiprocessing
import time

def tarea(nombre, duracion=2):
    """Simula una tarea independiente en un proceso separado."""

    print(f"[INICIO] {nombre}")
    time.sleep(duracion)
    print(f"[FIN] {nombre}")
def main():
    """Ejecuta dos tareas en paralelo usando procesos."""
    
    p1 = multiprocessing.Process(target=tarea, args=("Proceso 1",))
    p2 = multiprocessing.Process(target=tarea, args=("Proceso 2",))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print("[INFO] Todos los procesos han finalizado correctamente.")
if __name__ == "__main__":
    main()
