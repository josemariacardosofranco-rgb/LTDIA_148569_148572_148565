# Módulo com tudo o que escreve menus no ecrã e lê dados do teclado.

from texto import separar_palavras

# Largura da "moldura" do ecrã, em caracteres.
LARGURA = 50


def desenhar_cabecalho(subtitulo=""):
    """Desenha a moldura com o título do programa (e um subtítulo opcional)."""
    print()
    print("╔" + "═" * (LARGURA - 2) + "╗")
    print("║" + "GESTOR DE CONTEÚDOS TEXTUAIS".center(LARGURA - 2) + "║")
    if subtitulo != "":
        print("║" + subtitulo.center(LARGURA - 2) + "║")
    print("╚" + "═" * (LARGURA - 2) + "╝")


def mostrar_menu_inicial(numero_textos, numero_proibidas):
    """Mostra o menu inicial."""
    desenhar_cabecalho()
    print(" 1) Listar textos")
    print(" 2) Pesquisar textos por palavra-chave")
    print(" 3) Processar texto")
    print(" 4) Listar palavras proibidas")
    print(" 5) Adicionar palavra proibida")
    print(" 6) Apagar palavra proibida")
    print(" 7) Editar palavra proibida")
    print(" 0) Sair")
    print("\n ── Textos: " + str(numero_textos) + "  |  Palavras proibidas: " + str(numero_proibidas) + " ──")


def mostrar_menu_processamento(texto):
    """Mostra o menu de processamento do texto escolhido."""
    desenhar_cabecalho("Processamento de texto")
    print(" Texto:")
    print(" " + str(texto))
    print()
    print(" 1) Visualizar corpo")
    print(" 2) Ver tamanho do corpo")
    print(" 3) Listar palavras proibidas no texto")
    print(" 4) Realizar análise de sentimento")
    print(" 5) Criar relatório completo")
    print(" 6) Voltar ao menu inicial")


def ler_opcao(opcoes_validas):
    """Pede uma opção até o utilizador escrever uma que seja válida."""
    while True:
        escolha = input("\nEscolha uma opção: ").strip()
        if escolha in opcoes_validas:
            return escolha
        print("  [!] Opção inválida. Tente uma destas:", ", ".join(opcoes_validas))


def ler_id():
    """Pede o ID de um texto, repetindo enquanto não for um número."""
    while True:
        try:
            return int(input("\nIndique o ID do texto: "))
        except ValueError:
            print("  [!] O ID tem de ser um número inteiro.")


def ler_palavra(mensagem):
    """Pede uma palavra (sem espaços) e devolve-a em minúsculas."""
    while True:
        palavra = input(mensagem).strip().lower()
        if palavra == "":
            print("  [!] Não escreveu nada.")
        elif " " in palavra:
            print("  [!] Escreva apenas uma palavra (sem espaços).")
        else:
            return palavra


def ler_palavra_proibida(mensagem):
    """Pede uma palavra sem símbolos como o hífen, porque com eles nunca seria encontrada nos textos."""
    while True:
        palavra = ler_palavra(mensagem)
        # Se separar_palavras a deixa inteira, é assim que ela vai aparecer nos textos
        if separar_palavras(palavra) == [palavra]:
            return palavra
        print("  [!] Escreva a palavra só com letras, sem hífenes nem outros símbolos.")


def esperar_enter():
    """Pausa para o utilizador conseguir ler a mensagem."""
    input("\n(prima ENTER para continuar)")
