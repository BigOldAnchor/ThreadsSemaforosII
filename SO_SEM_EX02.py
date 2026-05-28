import random
import multiprocessing
import time

semaforo = None
cavaleiroPegouTocha = False
cavaleiroPegouPedra = False

def init(sem, cavT, cavP):
    global semaforo, cavaleiroPegouTocha, cavaleiroPegouPedra
    semaforo = sem
    cavaleiroPegouTocha = cavT
    cavaleiroPegouPedra = cavP
    
def cavaleiro(id):
    global semaforo

    cavaleiroCaminhando(id)
    with semaforo:
        chegouNaPorta(id)

def cavaleiroCaminhando(id):
    distancia: int = 0
    corredor: int = 0

    corredor = 2000
    
    while distancia < corredor:
        distancia += random.randint(2,4)
        time.sleep(0.5)

        if distancia >= 500:
            tochaNoCaminho(id)
        elif distancia >= 1500:
            pedraNoCaminho(id)
        print(f"{id+1}º Cavaleiro andou {distancia} e está {corredor - distancia} do fim do corredor.")

def tochaNoCaminho(id):
    if cavaleiroPegouTocha
