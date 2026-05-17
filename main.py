import random
from faker import Faker

class JogoForca:
    def __init__(self,):
        self.palavra = self.escolhendo_palavra()

    def gerar_palavras(self):
        fake = Faker(locale='pt_BR')
        return [fake.domain_word() for _ in range(10)]
    
    def escolhendo_palavra(self):
        return dict.fromkeys(random.choice(self.gerar_palavras()),"_")

    def mostrar_jogo(self):
        for espelho in self.palavra.values():
            print(espelho,end=" ")
    
    def fazer_jogada(self,caracter: str):
        for letra in self.palavra.keys():
            if caracter.lower() == letra.lower():
                self.palavra[letra] = letra


game = JogoForca()

print(game.palavra)

while True:
    game.mostrar_jogo()
    caracter = str(input("Tente a sorte...: "))
    game.fazer_jogada(caracter=caracter)
