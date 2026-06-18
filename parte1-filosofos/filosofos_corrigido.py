import threading
import time

GARFOS = [threading.Lock() for _ in range(5)]

def filosofo(i):
    primeiro = min(i, (i + 1) % 5)
    segundo = max(i, (i + 1) % 5)

    while True:
        print(f"Filósofo {i} pensando")
        time.sleep(1)

        print(f"Filósofo {i} com fome")

        GARFOS[primeiro].acquire()
        print(f"Filósofo {i} pegou garfo {primeiro}")

        GARFOS[segundo].acquire()
        print(f"Filósofo {i} pegou garfo {segundo}")

        print(f"Filósofo {i} comendo")
        time.sleep(1)

        GARFOS[segundo].release()
        GARFOS[primeiro].release()

threads = [threading.Thread(target=filosofo, args=(i,)) for i in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
