# Gestor de conteúdos textuais

Programa em Python, em modo consola, que ajuda moderadores a analisar textos: encontra palavras proibidas e calcula o sentimento de cada texto.

Projeto final de Fundamentos de Programação (LTDIA, ISCTE-Sintra, 2026/2027).

## Grupo

| Número | Nome |
|---|---|
| 148569 | Tomás Graça |
| 148572 | Lucas Delloye |
| 148565 | José Maria Cardoso Franco |

## Como executar

É preciso ter o Python 3 instalado. Não usa bibliotecas externas.

1. Descarregar o repositório.
2. Abrir um terminal na pasta `plataforma-gestao-textos/src`.
3. Executar:

```
python main.py
```

Para analisar outros textos, basta pôr ficheiros `.txt` na pasta `plataforma-gestao-textos/textos`: a primeira linha é o título, a segunda fica em branco e o resto é o corpo.

## Funcionalidades

- Carregar os textos e os léxicos a partir de ficheiros
- Listar os textos e pesquisá-los por palavra-chave
- Ver o corpo e o tamanho de um texto
- Encontrar as palavras proibidas de um texto e contar as ocorrências
- Analisar o sentimento do título e do corpo, tendo em conta as negações
- Criar um relatório completo e guardá-lo na pasta `relatorios`
- Listar, adicionar, editar e apagar palavras proibidas
