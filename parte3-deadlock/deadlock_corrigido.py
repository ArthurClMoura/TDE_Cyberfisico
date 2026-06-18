import threading
import time

A = threading.Lock()
B = threading.Lock()

def tarefa(nome):
    with A:
        print(nome, "pegou A")
        time.sleep(0.05)

        with B:
            print(nome, "pegou B")
            time.sleep(0.05)

t1 = threading.Thread(target=tarefa, args=("T1",))
t2 = threading.Thread(target=tarefa, args=("T2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Finalizado sem deadlock")
