import os

from analise_sentimento import AnaliseSentimento
from interface import (LARGURA, mostrar_menu_processamento, ler_opcao, ler_id, ler_palavra,
                       esperar_enter)
from palavras_proibidas import PalavrasProibidas
from texto import Texto

PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_TEXTOS = os.path.join(PASTA_PROJETO, "textos")
PASTA_LEXICOS = os.path.join(PASTA_PROJETO, "lexicos")
PASTA_RELATORIOS = os.path.join(PASTA_PROJETO, "relatorios")


class Gestor:

    def __init__(self):
        self.__lista_textos = []
        self.__lexico_palavras_proibidas = PalavrasProibidas(
            os.path.join(PASTA_LEXICOS, "lexico_palavras_proibidas.txt"))
        self.__lexico_analise_sentimento = AnaliseSentimento(
            os.path.join(PASTA_LEXICOS, "lexico_analise_sentimento.txt"))

    def get_lista_textos(self):
        return self.__lista_textos

    def get_lexico_palavras_proibidas(self):
        return self.__lexico_palavras_proibidas

    def get_lexico_analise_sentimento(self):
        return self.__lexico_analise_sentimento

    def carregar_dados(self):
        self.carregar_textos()
        try:
            self.__lexico_palavras_proibidas.carregar()
        except (OSError, ValueError):
            print("  [!] Não foi possível ler o léxico de palavras proibidas.")
        try:
            self.__lexico_analise_sentimento.carregar()
        except (OSError, ValueError):
            print("  [!] Não foi possível ler o léxico de análise de sentimento.")

    def carregar_textos(self):
        try:
            nomes = sorted(os.listdir(PASTA_TEXTOS))
        except OSError:
            print("  [!] Não foi possível abrir a pasta dos textos.")
            return

        for nome in nomes:
            if nome.lower().endswith(".txt"):
                try:
                    with open(os.path.join(PASTA_TEXTOS, nome), "r", encoding="utf-8-sig") as ficheiro:
                        self.adicionar_texto(nome, ficheiro.read())
                except (OSError, ValueError):
                    print("  [!] Não foi possível ler o ficheiro", nome, "(ignorado).")

    def adicionar_texto(self, nome, conteudo):
        conteudo = conteudo.strip()
        if conteudo == "":
            print("  [!] O ficheiro", nome, "está vazio (ignorado).")
            return
        linhas = conteudo.split("\n")
        titulo = linhas[0].strip()
        corpo = "\n".join(linhas[1:]).strip()
        id_texto = len(self.__lista_textos) + 1
        self.__lista_textos.append(Texto(id_texto, nome, titulo, corpo))

    def procurar_texto(self, id_texto):
        for texto in self.__lista_textos:
            if texto.get_id() == id_texto:
                return texto
        return []

    def listar_textos(self):
        print("\nTextos disponíveis (" + str(len(self.__lista_textos)) + "):")
        for texto in self.__lista_textos:
            print(" " + str(texto))

    def pesquisar_textos(self):
        palavra = ler_palavra("\nPalavra-chave a pesquisar: ")
        encontrados = []
        for texto in self.__lista_textos:
            if palavra in texto.get_titulo().lower() or palavra in texto.get_corpo().lower():
                encontrados.append(texto)

        if len(encontrados) == 0:
            print("\n[i] Não foram encontrados textos com", palavra)
        else:
            print("\nTextos encontrados (" + str(len(encontrados)) + "):")
            for texto in encontrados:
                print(" " + str(texto))

    def processar_texto(self):
        texto = self.procurar_texto(ler_id())
        if texto == []:
            print("\n  [!] Não existe nenhum texto com esse ID.")
            esperar_enter()
            return

        while True:
            mostrar_menu_processamento(texto)
            escolha = ler_opcao(["1", "2", "3", "4", "5", "6"])

            if escolha == "1":
                self.mostrar_corpo(texto)
            elif escolha == "2":
                self.mostrar_tamanho(texto)
            elif escolha == "3":
                self.__lexico_palavras_proibidas.listar_palavras_proibidas(texto)
            elif escolha == "4":
                self.mostrar_sentimento(texto)
            elif escolha == "5":
                self.mostrar_relatorio(texto)
            else:
                return

            esperar_enter()

    def listar_palavras_proibidas(self):
        palavras = self.__lexico_palavras_proibidas.get_palavras_proibidas()
        if len(palavras) == 0:
            print("\n[i] Ainda não há palavras proibidas.")
        else:
            print("\nPalavras proibidas (" + str(len(palavras)) + "):")
            numero = 1
            for palavra in palavras:
                print("  " + str(numero) + ". " + palavra)
                numero = numero + 1

    def adicionar_palavra_proibida(self):
        palavra = ler_palavra("\nPalavra proibida a adicionar: ")
        try:
            if self.__lexico_palavras_proibidas.adicionar_palavra(palavra):
                print("\n[✔] Palavra adicionada:", palavra)
            else:
                print("\n[i] Essa palavra já existe. Ignorada.")
        except OSError:
            print("\n  [!] Não foi possível atualizar o ficheiro.")

    def apagar_palavra_proibida(self):
        palavra = ler_palavra("\nPalavra proibida a apagar: ")
        try:
            if self.__lexico_palavras_proibidas.remover_palavra(palavra):
                print("\n[✔] Palavra apagada:", palavra)
            else:
                print("\n[i] Essa palavra não existe. Ignorada.")
        except OSError:
            print("\n  [!] Não foi possível atualizar o ficheiro.")

    def editar_palavras_proibidas(self):
        palavras = self.__lexico_palavras_proibidas.get_palavras_proibidas()
        antiga = ler_palavra("\nPalavra proibida a editar: ")
        if antiga not in palavras:
            print("\n[i] Essa palavra não existe. Ignorada.")
            return
        nova = ler_palavra("Nova palavra: ")
        if nova in palavras:
            print("\n[i] Essa palavra já existe. Ignorada.")
            return
        try:
            self.__lexico_palavras_proibidas.editar_palavra(antiga, nova)
            print("\n[✔] Palavra editada:", antiga, "->", nova)
        except OSError:
            print("\n  [!] Não foi possível atualizar o ficheiro.")

    def mostrar_corpo(self, texto):
        print("\n" + texto.get_corpo())

    def mostrar_tamanho(self, texto):
        print("\nO corpo tem", texto.get_tamanho(), "caracteres.")

    def mostrar_sentimento(self, texto):
        sentimento = self.__lexico_analise_sentimento
        print("\nSentimento do título:", sentimento.descrever_sentimento(texto.get_titulo()))
        print("Sentimento do corpo: ", sentimento.descrever_sentimento(texto.get_corpo()))

    def criar_relatorio(self, texto):
        encontradas = self.__lexico_palavras_proibidas.analisar_texto(texto)
        sentimento = self.__lexico_analise_sentimento
        linhas = []
        linhas.append("=" * LARGURA)
        linhas.append("RELATÓRIO DO TEXTO".center(LARGURA))
        linhas.append("=" * LARGURA)
        linhas.append("Nome do ficheiro: " + texto.get_nome_ficheiro())
        linhas.append("ID: " + str(texto.get_id()))
        linhas.append("Título: " + texto.get_titulo())
        linhas.append("Tamanho: " + str(texto.get_tamanho()) + " caracteres")
        if len(encontradas) == 0:
            linhas.append("Palavras proibidas: nenhuma")
        else:
            linhas.append("Palavras proibidas:")
            for par in encontradas:
                linhas.append("  - " + par[0] + " (" + str(par[1]) + "x)")
        linhas.append("Sentimento do título: " + sentimento.descrever_sentimento(texto.get_titulo()))
        linhas.append("Sentimento do corpo:  " + sentimento.descrever_sentimento(texto.get_corpo()))
        linhas.append("=" * LARGURA)
        return "\n".join(linhas)

    def mostrar_relatorio(self, texto):
        relatorio = self.criar_relatorio(texto)
        print("\n" + relatorio)
        nome = "relatório_" + str(texto.get_id()) + ".txt"
        try:
            os.makedirs(PASTA_RELATORIOS, exist_ok=True)
            with open(os.path.join(PASTA_RELATORIOS, nome), "w", encoding="utf-8") as ficheiro:
                ficheiro.write(relatorio + "\n")
            print("\n[✔] Relatório guardado em: relatorios/" + nome)
        except OSError:
            print("\n  [!] Não foi possível guardar o relatório.")
