import threading
import time

GARFOS = [threading.Lock() for _ in range(5)]

def filosofo(i):
    esq = GARFOS[i]
    dir = GARFOS[(i + 1) % 5]

    while True:
        print(f"Filósofo {i} pensando")
        time.sleep(1)

        print(f"Filósofo {i} com fome")

        esq.acquire()
        print(f"Filósofo {i} pegou garfo esquerdo")

        time.sleep(0.2)

        dir.acquire()
        print(f"Filósofo {i} pegou garfo direito")

        print(f"Filósofo {i} comendo")
        time.sleep(1)

        dir.release()
        esq.release()

threads = [threading.Thread(target=filosofo, args=(i,)) for i in range(5)]
for t in threads: t.start()
for t in threads: t.join()
