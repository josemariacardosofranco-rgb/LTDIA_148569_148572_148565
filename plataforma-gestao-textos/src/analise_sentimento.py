# Classe que guarda o léxico de sentimento e faz a análise de sentimento.

from ficheiros import ler_ficheiro
from texto import separar_palavras


class AnaliseSentimento:
    """Calcula o sentimento de um texto com base em regras."""

    def __init__(self, caminho):
        self.__caminho = caminho
        self.__palavras_positivas = {}  # dicionário palavra: pontuação (maior que 0)
        self.__palavras_negativas = {}  # dicionário palavra: pontuação (menor que 0)
        self.__palavras_negacao = []    # lista de palavras (sem pontuação)

    def get_palavras_positivas(self):
        return self.__palavras_positivas

    def get_palavras_negativas(self):
        return self.__palavras_negativas

    def get_palavras_negacao(self):
        return self.__palavras_negacao

    def carregar(self):
        """Lê o léxico do ficheiro, que está dividido em três partes com um título cada."""
        self.__palavras_positivas = {}
        self.__palavras_negativas = {}
        self.__palavras_negacao = []
        tipo = ""  # a parte do ficheiro onde estamos
        for linha in ler_ficheiro(self.__caminho).split("\n"):
            linha = linha.strip().lower()
            if linha == "palavras positivas:":
                tipo = "positivas"
            elif linha == "palavras negativas:":
                tipo = "negativas"
            elif linha == "palavras de negação:":
                tipo = "negação"
            elif linha != "":
                self.guardar_linha(tipo, linha)

    def guardar_linha(self, tipo, linha):
        """Guarda uma linha do léxico no sítio certo. Se estiver mal escrita, avisa e ignora."""
        if tipo == "negação":
            self.__palavras_negacao.append(linha)
            return
        try:
            partes = linha.split(":")          # "bom: 1" fica ["bom", " 1"]
            palavra = partes[0].strip()
            pontuacao = int(partes[1])
            if tipo == "positivas":
                self.__palavras_positivas[palavra] = pontuacao
            elif tipo == "negativas":
                self.__palavras_negativas[palavra] = pontuacao
        except (IndexError, ValueError):
            # IndexError: a linha não tem ":"; ValueError: a pontuação não é um número
            print("  [!] Linha ignorada no léxico de sentimento:", linha)

    def pontuacao_da_palavra(self, palavra):
        """Devolve a pontuação de uma palavra no léxico (0 se não estiver no léxico)."""
        if palavra in self.__palavras_positivas:
            return self.__palavras_positivas[palavra]
        if palavra in self.__palavras_negativas:
            return self.__palavras_negativas[palavra]
        return 0

    def analisar_sentimento(self, conteudo):
        """Devolve a pontuação total de sentimento de um texto, aplicando a regra da negação."""
        total = 0
        negacoes = 0
        for palavra in separar_palavras(conteudo):
            if palavra in self.__palavras_negacao:
                negacoes = negacoes + 1
            else:
                pontuacao = self.pontuacao_da_palavra(palavra)
                if pontuacao != 0:
                    if negacoes % 2 == 1:
                        pontuacao = -pontuacao
                    total = total + pontuacao
                    negacoes = 0
        return total

    def classificar_sentimento(self, total):
        """Converte a pontuação total numa classificação."""
        if total >= 3:
            return "Muito positivo"
        elif total >= 1:
            return "Positivo"
        elif total == 0:
            return "Neutro"
        elif total >= -2:
            return "Negativo"
        else:
            return "Muito negativo"

    def descrever_sentimento(self, conteudo):
        """Devolve a pontuação e a classificação, por exemplo: -2 (Negativo)."""
        total = self.analisar_sentimento(conteudo)
        return str(total) + " (" + self.classificar_sentimento(total) + ")"
