import threading
import time

A = threading.Lock()
B = threading.Lock()

def t1():
    A.acquire()
    print("T1 pegou A")
    time.sleep(0.05)
    print("T1 esperando B")
    B.acquire()

def t2():
    B.acquire()
    print("T2 pegou B")
    time.sleep(0.05)
    print("T2 esperando A")
    A.acquire()

threading.Thread(target=t1).start()
threading.Thread(target=t2).start()

time.sleep(2)
print("Threads ativas:", threading.enumerate())
