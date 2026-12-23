# Módulo com os caminhos das pastas e as funções que leem e escrevem ficheiros.

import os

# Este ficheiro está em plataforma-gestao-textos/src. Subindo duas vezes chega-se à
# pasta do projeto, por isso o programa funciona a partir de qualquer pasta.
PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PASTA_TEXTOS = os.path.join(PASTA_PROJETO, "textos")
PASTA_LEXICOS = os.path.join(PASTA_PROJETO, "lexicos")
PASTA_RELATORIOS = os.path.join(PASTA_PROJETO, "relatorios")

FICHEIRO_PROIBIDAS = os.path.join(PASTA_LEXICOS, "lexico_palavras_proibidas.txt")
FICHEIRO_SENTIMENTO = os.path.join(PASTA_LEXICOS, "lexico_analise_sentimento.txt")


def ler_ficheiro(caminho):
    """Devolve todo o conteúdo de um ficheiro de texto. Se não conseguir abrir, dá OSError."""
    try:
        # "utf-8-sig" é UTF-8, mas ignora a marca invisível que o Windows pode pôr no início
        with open(caminho, "r", encoding="utf-8-sig") as ficheiro:
            return ficheiro.read()
    except UnicodeDecodeError:
        # O ficheiro não está em UTF-8: lê-se com a codificação antiga do Windows
        with open(caminho, "r", encoding="cp1252", errors="replace") as ficheiro:
            return ficheiro.read()


def escrever_ficheiro(caminho, conteudo):
    """Escreve o conteúdo no ficheiro (substitui o que lá estava) e cria a pasta se não existir."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    # Escreve primeiro num ficheiro temporário: se der erro a meio, o original não se perde
    temporario = caminho + ".tmp"
    with open(temporario, "w", encoding="utf-8") as ficheiro:
        ficheiro.write(conteudo)
    os.replace(temporario, caminho)
