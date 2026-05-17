import random
import unicodedata


class WordParser:
    @staticmethod
    def normalizar(texto):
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
            "aspirador de pó", "ar condicionado", "máquina de lavar", "secadora de roupas", "forno elétrico",
            "micro-ondas", "cafeteira elétrica", "liquidificador industrial", "processador de alimentos", "batedeira planetária",
            "fogão cooktop", "exaustor de cozinha", "geladeira frost free", "freezer horizontal", "purificador de água",
            "computador desktop", "estação de trabalho", "servidor de rede", "roteador wi-fi", "switch de rede",
            "monitor ultrawide", "placa de vídeo", "memória ram", "disco rígido", "unidade ssd",
            "teclado mecânico", "mouse gamer", "headset profissional", "microfone condensador", "webcam full hd",
            "impressora laser", "scanner de documentos", "projetor multimídia", "quadro branco", "televisão smart",
            "sofá retrátil", "mesa de jantar", "cadeira ergonômica", "estante de livros", "armário planejado",
            "guarda roupa embutido", "cama box casal", "colchão ortopédico", "travesseiro viscoelástico", "cortina blackout",
            "tapete felpudo", "luminária de teto", "abajur de mesa", "ventilador de teto", "lâmpada led inteligente",
            "relógio de parede", "espelho decorativo", "quadro abstrato", "vaso de cerâmica", "escultura decorativa",
            "carro esportivo", "motocicleta off road", "bicicleta elétrica", "capacete de segurança", "painel digital",
            "volante esportivo", "câmbio automático", "freio ABS", "airbag frontal", "cinto de segurança",
            "navio cargueiro", "avião comercial", "helicóptero tático", "submarino nuclear", "drone de vigilância",
            "estetoscópio digital", "termômetro infravermelho", "aparelho de pressão", "seringa descartável", "máscara cirúrgica",
            "luva de látex", "bisturi cirúrgico", "mesa cirúrgica", "monitores hospitalares", "respirador mecânico",
            "martelo pneumático", "furadeira industrial", "serra circular", "esmerilhadeira angular", "compressor de ar",
            "andaime metálico", "escavadeira hidráulica", "guindaste telescópico", "retroescavadeira", "betoneira elétrica",
            "painel solar", "turbina eólica", "gerador elétrico", "bateria de lítio", "inversor de energia",
            "satélite artificial", "estação espacial", "telescópio espacial", "radar meteorológico", "antena parabólica"
        ]
        return palavras
    
    def escolher_palavra(self):
        return [
            ["-" if word == " " or word == "-" else word,
             "-" if word == " " or word == "-" else "_"] 
            for word in random.choice(self.gerar_palavras())
            ]

    def mostrar_jogo(self):
        for letra in self.palavra:
            print(letra[1],end=" ")
        print('\n')

        if self.memoria:
            print(f'Palavras já tentadas: {self.memoria}\n')
    
    def fazer_jogada(self,caracter: str):
        for i,letra in enumerate(self.palavra):
            if WordParser.normalizar(caracter) == WordParser.normalizar(letra[0]):
                self.palavra[i][1] = letra[0]
        
        self.memoria.append(WordParser.normalizar(caracter.lower()))
        self.qtd_rodadas -= 1

    def ganhou(self) -> bool:
        palavra_origem = ''.join([letra[0] for letra in self.palavra])
        palavra_espelho = ''.join([letra[1] for letra in self.palavra])

        if palavra_origem == palavra_espelho: 
            print(f'\nParabéns...\nA palavra era: {palavra_origem}')
            return True
        else: 
            False

    def nao_ha_rodadas_disponiveis(self) -> bool:
        if self.qtd_rodadas == 0: 
            print(f'\nNão foi dessa vez...\nA palavra era: {''.join([letra[0] for letra in self.palavra])}')
            return True
        else: 
            return False


game = JogoForca(qtd_rodadas=20)

while True:
    game.mostrar_jogo()
    print(f'Rodada {game.qtd_rodadas}\n\n')

    while True:
        caracter = str(input("Tente a sorte...: "))

        if len(caracter) >= 2:
            print('\nApenas um caracter por vez...\n')
            game.mostrar_jogo()
            continue

        if WordParser.normalizar(caracter.lower()) in game.memoria:
            print('\nLetra já tentada, tente novamente...\n')
            game.mostrar_jogo()
            continue

        game.fazer_jogada(caracter=caracter)
        break

    if game.ganhou():
        break

    if game.nao_ha_rodadas_disponiveis():
        break