import requests
import time
import random
import threading

class BotGioco:
    def __init__(self, nome):
        self.nome = nome
        self.code = None
        self.listanomi = []

    def autenticati(self):
        risposta = requests.get(f"https://sososisi.isonlab.net/api/auth?name={self.nome}")
        dati = risposta.json()
        self.code = dati['code']
        self.nome = dati['name']
        print(f"Autenticato come {self.nome}, code: {self.code}")

    def thread_ping(self):
        while True:
            time.sleep(3.8)
            ping = requests.get(f"https://sososisi.isonlab.net/api/ping?code={self.code}&visible=visible")
            print("[PING]", ping.json())

    def thread_sparo(self):
        while True:
            lista = requests.get(f"https://sososisi.isonlab.net/api/players?code={self.code}")
            risposta_http = lista.json()

            if not risposta_http.get('ok'):
                continue

            self.listanomi = []
            for player in risposta_http['players']:
                if player['canBeShot'] and player['name'] != self.nome:
                    self.listanomi.append(player['name'])

            if self.listanomi:
                for _ in range(20):
                    target = random.choice(self.listanomi)
                    shoot = requests.get(f"https://sososisi.isonlab.net/api/fire?code={self.code}&target={target}")
                    risposta_sparo = shoot.json()
                    print("[SPARO]", risposta_sparo)

                    if not risposta_sparo.get('ok'):
                        print("Bersaglio sparito")
                        break
            else:
                print("Nessun bersaglio disponibile...")

    def avvia(self):
        self.autenticati()

        t1 = threading.Thread(target=self.thread_ping, daemon=True)
        t2 = threading.Thread(target=self.thread_sparo, daemon=True)
        

        t1.start()
        t2.start()

        while True:
            time.sleep(0.1)



bot = BotGioco("Franco_jr")
bot.avvia()