import random
import unicodedata


class WordParser:
    def __init__(self):
        pass
        
    def normalizar(self,texto):
        return ''.join(
            c for c in unicodedata.normalize('NFD', texto.lower())
            if unicodedata.category(c) != 'Mn'
        )
    
class JogoForca:
    def __init__(self,qtd_rodadas: int):
        self.palavra = self.escolher_palavra()
        self.qtd_rodadas = qtd_rodadas
        self.memoria = []

    def gerar_palavras(self):
        palavras = [
            "mesa", "cadeira", "porta", "janela", "cama", "sofá", "televisão", "geladeira", "fogão", "microondas",
            "computador", "notebook", "teclado", "mouse", "monitor", "celular", "carregador", "fone", "impressora", "câmera",
            "livro", "caderno", "caneta", "lápis", "borracha", "régua", "mochila", "estojo", "papel", "tesoura",
            "garrafa", "copo", "prato", "talher", "colher", "garfo", "faca", "panela", "frigideira", "xícara",
            "toalha", "sabão", "escova", "pente", "espelho", "travesseiro", "cobertor", "tapete", "armário", "cabide",
            "relógio", "quadro", "vela", "lâmpada", "ventilador", "ar condicionado", "aspirador", "balde", "vassoura", "rodo",
            "bicicleta", "carro", "ônibus", "moto", "capacete", "chave", "carteira", "bolsa", "óculos", "guarda chuva",
            "camisa", "calça", "sapato", "meia", "jaqueta", "vestido", "anel", "pulseira", "colar", "boné",
            "martelo", "parafuso", "prego", "furadeira", "alicate", "serrote", "escada", "caixa", "corda", "lanterna",
            "controle", "bateria", "pendrive", "roteador", "caixa de som", "tablet", "drone", "console", "alarme"
            ]
        return palavras
    
    def escolher_palavra(self):
        return [[word,"-" if word == " " else "_"] for word in random.choice(self.gerar_palavras())]

    def mostrar_jogo(self):
        for letra in self.palavra:
            print(letra[1],end=" ")
        print('\n')
        print(f'Palavras já tentadas: {self.memoria}\n')
    
    def fazer_jogada(self,caracter: str):
        for i,letra in enumerate(self.palavra):
            if WordParser.normalizar(caracter) == WordParser.normalizar(letra[0]):
                self.palavra[i][1] = letra[0]
        
        self.memoria.append(WordParser.normalizar(caracter.upper()))
        self.qtd_rodadas -= 1

    def ganhou(self) -> bool:
        palavra_origem = ''.join([letra[0] for letra in self.palavra])
        palavra_espelho = ''.join([letra[1] for letra in self.palavra])

        if palavra_origem == palavra_espelho: 
            print(f'\nParabéns...\nA palavra era: {''.join([letra[0] for letra in self.palavra])}')
            return True
        else: False

    def nao_ha_rodadas_disponiveis(self) -> bool:
        if self.qtd_rodadas == 0: 
            print(f'\nNão foi dessa vez...\nA palavra era: {''.join([letra[0] for letra in self.palavra])}')
            return True
        else: False


game = JogoForca(qtd_rodadas=20)

while True:
    game.mostrar_jogo()
    print(f'Rodada {game.qtd_rodadas}\n\n')

    while True:
        caracter = str(input("Tente a sorte...: "))
        if len(caracter) >= 2:
            print('\nApenas um caracter por vez...\n')
            continue

        if WordParser.normalizar(caracter.upper()) in game.memoria:
            print('\nLetra já tentada, tente novamente...\n')
            continue

        game.fazer_jogada(caracter=caracter)
        break

    if game.ganhou():
        break

    if game.nao_ha_rodadas_disponiveis():
        break