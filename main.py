import random
from faker import Faker

class JogoForca:
    def __init__(self,qtd_rodadas: int):
        self.palavra = self.escolher_palavra()
        self.qtd_rodadas = qtd_rodadas

    def gerar_palavras(self):
        fake = Faker(locale='pt_BR')
        return [fake.domain_word() for _ in range(10)]
    
    def escolher_palavra(self):
        return dict.fromkeys(random.choice(self.gerar_palavras()),"_")

    def mostrar_jogo(self):
        for espelho in self.palavra.values():
            print(espelho,end=" ")
        print('\n')
    
    def fazer_jogada(self,caracter: str):
        for letra in self.palavra.keys():
            if caracter.lower() == letra.lower():
                self.palavra[letra] = letra
            
        self.qtd_rodadas -= 1

    def ganhou(self) -> bool:
        palavra_origem = ''.join(self.palavra.keys())
        palavra_espelho = ''.join(self.palavra.values())

        if palavra_origem == palavra_espelho: return True
        else: False

    def ha_rodadas_disponiveis(self) -> bool:
        if self.qtd_rodadas == 0: return False
        else: True


game = JogoForca(qtd_rodadas=10)

print(game.palavra)

while True:
    game.mostrar_jogo()
    print(f'Rodada {game.qtd_rodadas}\n\n')
    caracter = str(input("Tente a sorte...: "))
    game.fazer_jogada(caracter=caracter)

    if game.ganhou():
        break

    if game.ha_rodadas_disponiveis():
        break
