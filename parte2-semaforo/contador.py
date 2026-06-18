import threading
import time

T = 8
M = 200000
contador = 0

def sem_sync():
    global contador
    for i in range(M):
        temp = contador
        if i % 100 == 0:
            time.sleep(0)
        temp = temp + 1
        contador = temp

def com_sync(sem):
    global contador
    for _ in range(M):
        sem.acquire()
        try:
            temp = contador
            temp = temp + 1
            contador = temp
        finally:
            sem.release()

print("=== SEM SINCRONIZAÇÃO ===")
contador = 0
inicio = time.perf_counter()
threads = [threading.Thread(target=sem_sync) for _ in range(T)]
for t in threads: t.start()
for t in threads: t.join()
print("Esperado:", T*M)
print("Obtido:", contador)
print("Tempo:", time.perf_counter()-inicio)

print("\n=== COM SEMÁFORO ===")
contador = 0
sem = threading.Semaphore(1)
inicio = time.perf_counter()
threads = [threading.Thread(target=com_sync, args=(sem,)) for _ in range(T)]
for t in threads: t.start()
for t in threads: t.join()
print("Esperado:", T*M)
print("Obtido:", contador)
print("Tempo:", time.perf_counter()-inicio)
