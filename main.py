import random
from faker import Faker

class JogoForca:
    def __init__(self,):
        self.palavra = self.escolher_palavra()

    def gerar_palavras(self):
        fake = Faker(locale='pt_BR')
        return [fake.domain_word() for _ in range(10)]
    
    def escolher_palavra(self):
        return dict.fromkeys(random.choice(self.gerar_palavras()),"_")

    def mostrar_jogo(self):
        for espelho in self.palavra.values():
            print(espelho,end=" ")
    
    def fazer_jogada(self,caracter: str):
        for letra in self.palavra.keys():
            if caracter.lower() == letra.lower():
                self.palavra[letra] = letra

    def ganhou(self) -> bool:
        palavra_origem = ''.join(self.palavra.keys())
        palavra_espelho = ''.join(self.palavra.values())

        if palavra_origem == palavra_espelho:
            return True
        else:
            False

game = JogoForca()

print(game.palavra)

while True:
    game.mostrar_jogo()
    caracter = str(input("Tente a sorte...: "))
    game.fazer_jogada(caracter=caracter)
