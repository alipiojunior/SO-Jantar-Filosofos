import threading
import time
import random
import logging

logging.basicConfig(level=logging.INFO,
                    format='[%(asctime)s] (%(threadName)s) %(message)s',
                    datefmt='%H:%M:%S')

REFEICOES_POR_FILOSOFO = 3

class Filosofo(threading.Thread):
    
    def __init__(self, id, garfo_esquerda, garfo_direita, num_filosofos, num_refeicoes):
        super().__init__(name=f"Filósofo {id}")
        self.id = id 
        self.garfo_esquerda = garfo_esquerda
        self.garfo_direita = garfo_direita
        self.num_filosofos = num_filosofos
        self.num_refeicoes = num_refeicoes
        self.refeicoes_feitas = 0

    def run(self):
        
        for _ in range(self.num_refeicoes):
            self.pensar()
            self.pegar_garfos_e_comer()
            self.devolver_garfos()
        
        logging.info(f"comeu {self.num_refeicoes} vezes e está satisfeito. Deixando a mesa.")


    def pensar(self):
        tempo = random.uniform(1, 4)
        logging.info(f"está PENSANDO por {tempo:.2f}s")
        time.sleep(tempo)

    def pegar_garfos_e_comer(self):
        logging.info(f"está com FOME (refeição {self.refeicoes_feitas + 1}/{self.num_refeicoes}) e tentando pegar os garfos")

        if self.id == self.num_filosofos:
            logging.info("é o último, tenta pegar o garfo da DIREITA (inverso)")
            primeiro_garfo, segundo_garfo = self.garfo_direita, self.garfo_esquerda
        else:
            logging.info("tenta pegar o garfo da ESQUERDA")
            primeiro_garfo, segundo_garfo = self.garfo_esquerda, self.garfo_direita

        primeiro_garfo.acquire() 
        logging.info("pegou o primeiro garfo")
        
        time.sleep(0.1) 
        
        segundo_garfo.acquire() 

        self.comer()

    def comer(self):
        tempo = random.uniform(2, 5)
        self.refeicoes_feitas += 1
        logging.info(f"conseguiu os dois garfos e está COMENDO por {tempo:.2f}s")
        time.sleep(tempo)

    def devolver_garfos(self):
        self.garfo_esquerda.release()
        self.garfo_direita.release()
        logging.info("terminou de comer e DEVOLVEU os garfos")


def iniciar_jantar():
    NUM_FILOSOFOS = 5
    
    garfos = [threading.Lock() for _ in range(NUM_FILOSOFOS)]
    filosofos = []
    
    for i in range(1, NUM_FILOSOFOS + 1):
        
        garfo_esquerda = garfos[i - 1]
        garfo_direita = garfos[i % NUM_FILOSOFOS]
        
        filosofo = Filosofo(i, garfo_esquerda, garfo_direita, NUM_FILOSOFOS, REFEICOES_POR_FILOSOFO)
        filosofos.append(filosofo)

    logging.info(f"O jantar está começando! {NUM_FILOSOFOS} filósofos vão comer {REFEICOES_POR_FILOSOFO} vezes cada.")

    for f in filosofos:
        f.start()

    for f in filosofos:
        f.join()

    logging.info("Todos os filósofos comeram e foram embora. O jantar TERMINOU.")

if __name__ == "__main__":
    iniciar_jantar()