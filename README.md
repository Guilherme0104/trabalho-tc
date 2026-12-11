# Simulador de Máquina de Turing com Instruções Quádruplas

Trabalho da disciplina de **Teoria da Computação**, ministrada pelo Prof. Alexandre Arruda.

Entre as opções propostas, a equipe escolheu a **opção 2**: implementar uma máquina de Turing com instrução quádrupla. O simulador lê um programa de um arquivo de texto, monta a fita com as entradas e mostra a execução passo a passo.

## Como executar

É necessário ter o Python 3 instalado. Não há dependências externas.

Na raiz do projeto:

```bash
python -m src.main <arquivo do programa> <entradas>
```

Exemplo:

```bash
python -m src.main maquina_turing/soma.txt 11 111
```

> Execute sempre com `python -m src.main`. O comando `python src/main.py` não funciona, por causa dos imports relativos.

As entradas são separadas por espaço e não podem conter `B`, que representa o branco. Se um programa entrar em loop infinito, interrompa com `Ctrl+C`.

## Formato do programa

Cada linha do arquivo contém uma instrução com quatro campos:

| Instrução | Significado |
|---|---|
| `qi sj sk ql` | No estado `qi`, ao ler `sj`, escreve `sk` e vai para o estado `ql`. |
| `qi sj R ql` | No estado `qi`, ao ler `sj`, move o cabeçote para a direita e vai para `ql`. |
| `qi sj L ql` | No estado `qi`, ao ler `sj`, move o cabeçote para a esquerda e vai para `ql`. |

- O estado inicial é sempre `q1`.
- Linhas vazias são ignoradas, assim como o texto depois de `#` (comentário).
- A máquina é determinística: não pode haver duas instruções para o mesmo par `qi sj`.

## Funcionamento

- **Fita:** infinita só para a direita. Começa com um branco na posição zero, e as entradas são separadas por um branco. As entradas `abc` e `def` formam a fita `BabcBdef`.
- **Cabeçote:** começa na posição zero.
- **Parada:** a máquina para quando não há instrução para o par `qi sj` atual. A saída é o conteúdo da fita nesse momento.
- **Comando `L` na posição zero:** entre as opções do enunciado, escolhemos manter o cabeçote na mesma posição e continuar.

A cada passo são mostrados a instrução executada, o estado, a posição do cabeçote e a fita, com o símbolo sob o cabeçote entre colchetes:

```
Passo 4: instrução 'q2 B 1 q3' (cabeçote na posição 3)
  estado: q3     cabeçote: 3    fita: B11[1]111
```

## Exemplos

| Programa | O que faz | Entrada | Saída |
|---|---|---|---|
| `soma.txt` | Soma dois números em unário | `11 111` | `B11111` |
| `sucessor.txt` | Soma 1 a um número em unário | `111` | `B1111` |
| `complemento.txt` | Troca 0 por 1 e 1 por 0 | `0110` | `B1001` |
| `esquerda_pos0.txt` | Demonstra o comando `L` na posição zero | nenhuma | `*` |

```bash
python -m src.main maquina_turing/soma.txt 11 111
python -m src.main maquina_turing/sucessor.txt 111
python -m src.main maquina_turing/complemento.txt 0110
python -m src.main maquina_turing/esquerda_pos0.txt
```

## Estrutura do projeto

```
.
├── maquina_turing/            # Programas de exemplo
│   ├── complemento.txt
│   ├── esquerda_pos0.txt
│   ├── soma.txt
│   └── sucessor.txt
├── src/
│   ├── main.py                # Ponto de entrada: argumentos e exibição dos resultados
│   ├── maquina.py             # Fita, estados, alfabeto e execução passo a passo
│   └── parser.py              # Leitura e validação das instruções
├── ATIVIDADE DE TEORIA DA COMPUTAÇÃO.pdf
├── LICENSE
└── README.md
```

## Equipe

- Luis Guilherme Xavier da Silva
- Any Mélani Fernandes Vieira
- Luis Fernando de Sá Amorim

## Vídeo explicativo

[Assistir ao vídeo no Google Drive](https://drive.google.com/drive/folders/1GFTJ8aNucBb49hrhxz6CnNt6_RsXKuWY)
