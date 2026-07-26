# 8-Puzzle Game em Python

Uma implementação clássica do jogo **8-Puzzle** (Jogo dos Oito) desenvolvida em Python utilizando a biblioteca **Pygame**.

## Demonstração

| Jogo Embaralhado | Jogo Resolvido (Vitória) |
| :---: | :---: |
| <img width="832" height="864" alt="8-puzzle Inicial" src="https://github.com/user-attachments/assets/ac349cb9-54a1-4010-a9dc-77254b720ee3" />| <img width="832" height="864" alt="8-puzzle Final" src="https://github.com/user-attachments/assets/a399db1b-e06f-41da-b4ee-e4f46afb0fd7" />|

## Sobre o Projeto
O **8-Puzzle** é um quebra-cabeça tradicional que consiste em uma grade 3x3 com 8 peças numeradas de 1 a 8 e um espaço vazio. O objetivo do jogo é ordenar as peças em sequência lógica movendo-as para o espaço vazio.
### Destaques do Projeto
* **Verificação de Solvabilidade**: O algoritmo calcula a quantidade de inversões do estado inicial para garantir que o tabuleiro gerado aleatoriamente **sempre tenha solução**.
* **Interface Gráfica Amigável**: Tela de abertura introdutória e visual dinâmico construído do zero no Pygame.
* **Mapeamento Intuitivo de Teclas**: Ao pressionar uma seta, o número na direção correspondente desliza em direção ao espaço vazio.

## Objetivo do Jogo
Organize os números da seguinte forma:

```text
 1 | 2 | 3 
---+---+---
 4 | 5 | 6 
---+---+---
 7 | 8 |
```
## Como Jogar?
0. Clique no botão **"continuar"** na tela inicial para iniciar a partida.
1. Utilize as **setas do teclado** (▲, ▼, ◄, ►) para mover os blocos adjacentes para o espaço em branco.
2. Organize todos os números de **1 a 8** para vencer o jogo e ver a mensagem de vitória!

## Como Executar o Projeto
Certifique-se de ter o Python 3 e a biblioteca Pygame instalados na sua máquina.

0. Clone este repositório
1. Instale o Pygame (caso ainda não tenha instalado):
```bash
pip install pygame
```
2. Execute o jogo

## Tecnologias Utilizadas
* **Python**: Linguagem de programação principal.
* **Pygame**: Biblioteca utilizada para a criação da interface gráfica e manipulação de eventos.

## Desenvolvedor
Projeto desenvolvido por Raphael Bassil Costa Geraldine [(@Raphael-Geraldine)](https://github.com/raphael-geraldine).
