from texto import separar_palavras


class AnaliseSentimento:

    def __init__(self, caminho):
        self.__caminho = caminho
        self.__palavras_positivas = {}
        self.__palavras_negativas = {}
        self.__palavras_negacao = []

    def get_palavras_positivas(self):
        return self.__palavras_positivas

    def get_palavras_negativas(self):
        return self.__palavras_negativas

    def get_palavras_negacao(self):
        return self.__palavras_negacao

    def carregar(self):
        tipo = ""
        with open(self.__caminho, "r", encoding="utf-8-sig") as ficheiro:
            for linha in ficheiro:
                linha = linha.strip().lower()
                if linha == "palavras positivas:":
                    tipo = "positivas"
                elif linha == "palavras negativas:":
                    tipo = "negativas"
                elif linha == "palavras de negação:":
                    tipo = "negação"
                elif tipo == "negação" and linha != "":
                    self.__palavras_negacao.append(linha)
                elif ":" in linha:
                    partes = linha.split(":")
                    if tipo == "positivas":
                        self.__palavras_positivas[partes[0].strip()] = int(partes[1])
                    elif tipo == "negativas":
                        self.__palavras_negativas[partes[0].strip()] = int(partes[1])

    def pontuacao_da_palavra(self, palavra):
        if palavra in self.__palavras_positivas:
            return self.__palavras_positivas[palavra]
        if palavra in self.__palavras_negativas:
            return self.__palavras_negativas[palavra]
        return 0

    def analisar_sentimento(self, conteudo):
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
        total = self.analisar_sentimento(conteudo)
        return str(total) + " (" + self.classificar_sentimento(total) + ")"
