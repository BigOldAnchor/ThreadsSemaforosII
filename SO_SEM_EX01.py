import random
import time
import multiprocessing

semaforos = {}

def init(sems):
    global semaforos
    semaforos = sems

def aviao(id, pista):
    global semaforos

    aviaoChegou(id)
    aviaoManobra(id)
    aviaoTaxia(id)
    
    with semaforos[pista]:
        aviaoDecolagem(id, pista)

    aviaoAfastamento(id)

def aviaoChegou(id):
    print(f"Avião {id + 1} chegou na pista")

def aviaoManobra(id):
    tempoManobra = random.randint(300, 700) / 1000
    time.sleep(tempoManobra)
    print(f"Avião {id+1} manobrou por {tempoManobra} milisegundos")

def aviaoTaxia(id):
    tempoTaxia = random.randint(500, 1000) / 1000
    time.sleep(tempoTaxia)
    print(f"Avião {id+1} taxiou por {tempoTaxia} milisegundos na pista ")

def aviaoAfastamento(id):
    tempoAfastamento = random.randint(300, 700) / 1000
    time.sleep(tempoAfastamento)
    print(f"Avião {id+1} afastou-se por {tempoAfastamento} milisegundos")

def aviaoDecolagem(id, pista):
    tempoDecolagem = random.randint(300, 700) / 1000
    time.sleep(tempoDecolagem)
    print(f"Avião {id+1} decolou por {tempoDecolagem} milisegundos na pista {pista}")

def main():
    j: int = 0
    params = [(0,0)]*12
    sems = None

    for j in range(12):
        decisao = random.randint(1,2)
        if decisao == 1:
            pista = "NORTE"
        else:
            pista = "SUL"
        params[i] = (i,pista)

    with multiprocessing.Manager() as manager:

        sems = {
            "NORTE": manager.Semaphore(1),
            "SUL": manager.Semaphore(1),
        }
        
        with multiprocessing.Pool(
            processes=12,
            initializer=init,
            initargs=(sems,)
        ) as pool:

            pool.starmap(aviao, params)

if __name__ == "__main__":
    main()
