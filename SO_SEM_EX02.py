import random
import multiprocessing
import time

semaforo = None
cavaleiroPegouTocha = False
cavaleiroPegouPedra = False
portaCerta: int = 0

portaCerta = random.randint(1,4)

def init(sem):
    global semaforo
    semaforo = sem
    
def cavaleiro(id):
    global semaforo

    cavaleiroCaminhando(id)
    with semaforo:
        chegouNaPorta(id)

def cavaleiroCaminhando(id):
    global cavaleiroPegouTocha, cavaleiroPegouPedra
    velocidade: int = 0
    distanciaCorrida: int = 0
    corredor: int = 0

    corredor = 2000
    bonus = 0
    
    while distanciaCorrida < corredor:
        if distanciaCorrida >= 500:
            tochaNoCaminho(id, bonus)
        if distanciaCorrida >= 1500:
            pedraNoCaminho(id, bonus)
        
        velocidade = random.randint(2,4) + bonus     
            
        distanciaCorrida += velocidade    
        time.sleep(0.05)
        
        print(f"{id+1}º Cavaleiro andou {distanciaCorrida} e está {corredor - distanciaCorrida} do fim do corredor.")

def tochaNoCaminho(id, d):
    global cavaleiroPegouTocha
    if not cavaleiroPegouTocha:
        d += 2
        cavaleiroPegouTocha = True
        print(f"{id+1}º cavaleiro pegou a tocha e está mais rápido!")

def pedraNoCaminho(id, d):
    global cavaleiroPegouPedra
    if not cavaleiroPegouPedra:
        d += 2
        cavaleiroPegouPedra = True
        print(f"{id+1}º cavaleiro pegou a pedra brilhante e está mais rápido!")

def chegouNaPorta(id):
    portas = [1,2,3,4]
    primeiraPorta = portas[0]
    portaEscolhida = random.randint(primeiraPorta,len(portas))
    
    if portaEscolhida == portaCerta:
        print(f"{id+1}º Cavaleiro escolheu a porta certa e se salvou!")
    else:
        print(f"{id+1}º Cavaleiro escolheu a porta errada e foi devorado por um monstro!")
    
    portas.remove(portaEscolhida)

def main():
    j: int = 0
    params = [0] * 4
    sem = None
    
    for j in range(4):
        params[j] = j
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)
        
        with multiprocessing.Pool(
            processes = 4,
            initializer=init,
            initargs=(sem,)
        ) as pool:
            pool.map(cavaleiro, params)

if __name__ == "__main__":
    main()