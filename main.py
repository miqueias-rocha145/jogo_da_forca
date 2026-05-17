import random
import unicodedata

class JogoForca:
    def __init__(self,qtd_rodadas: int):
        self.palavra = self.escolher_palavra()
        self.qtd_rodadas = qtd_rodadas

    def gerar_palavras(self):
        palavras = [
            "mesa", "cadeira", "porta", "janela", "cama", "sofá", "televisão", "geladeira", "fogão", "microondas",
            "computador", "notebook", "teclado", "mouse", "monitor", "celular", "carregador", "fone", "impressora", "câmera",
            "livro", "caderno", "caneta", "lápis", "borracha", "régua", "mochila", "estojo", "papel", "tesoura",
            "garrafa", "copo", "prato", "talher", "colher", "garfo", "faca", "panela", "frigideira", "xícara",
            "toalha", "sabão", "escova", "pente", "espelho", "travesseiro", "cobertor", "tapete", "armário", "cabide",
            "relógio", "quadro", "vela", "lâmpada", "ventilador", "arcondicionado", "aspirador", "balde", "vassoura", "rodo",
            "bicicleta", "carro", "ônibus", "moto", "capacete", "chave", "carteira", "bolsa", "óculos", "guardachuva",
            "camisa", "calça", "sapato", "meia", "jaqueta", "vestido", "anel", "pulseira", "colar", "boné",
            "martelo", "parafuso", "prego", "furadeira", "alicate", "serrote", "escada", "caixa", "corda", "lanterna",
            "controle", "bateria", "pendrive", "roteador", "caixadesom", "tablet", "drone", "console", "joystick", "alarme"
            ]
        return random.choice(palavras)
    
    def escolher_palavra(self):
        return dict.fromkeys(random.choice(self.gerar_palavras()),"_")

    def mostrar_jogo(self):
        for espelho in self.palavra.values():
            print(espelho,end=" ")
        print('\n')

    def normalizar(texto):
        return ''.join(
            c for c in unicodedata.normalize('NFD', texto.lower())
            if unicodedata.category(c) != 'Mn'
        )
    
    def fazer_jogada(self,caracter: str):
        for letra in self.palavra.keys():
            if caracter.lower() == letra.lower():
                self.palavra[letra] = letra
            
        self.qtd_rodadas -= 1

    def ganhou(self) -> bool:
        palavra_origem = ''.join(self.palavra.keys())
        palavra_espelho = ''.join(self.palavra.values())

        if palavra_origem == palavra_espelho: 
            print(f'\nParabéns...\nA palavra era: {''.join(self.palavra.keys())}')
            return True
        else: False

    def nao_ha_rodadas_disponiveis(self) -> bool:
        if self.qtd_rodadas == 0: 
            print(f'\nNão foi dessa vez...\nA palavra era: {''.join(self.palavra.keys())}')
            return True
        else: False


game = JogoForca(qtd_rodadas=10)

while True:
    game.mostrar_jogo()
    print(f'Rodada {game.qtd_rodadas}\n\n')
    while True:
        caracter = str(input("Tente a sorte...: "))

        if len(caracter) >= 2:
            print('\nApenas um caracter por vez...\n')
            continue

        game.fazer_jogada(caracter=caracter)
        break

    if game.ganhou():
        break

    if game.nao_ha_rodadas_disponiveis():
        break
