# Atividade de Teoria da Computação

Trabalho da disciplina de Teoria da Computação, ministrada pelo **Prof. Alexandre Arruda**.

## Informações gerais

- **Equipe:** no máximo 3 pessoas (mais que isso implica redução de 20% da nota por membro excedente).
- **Plágio:** não é permitido (resulta em reprovação sem conexão e/ou escala).
- **Data de entrega:** 06/12/2026, via atividade no SIGAA.
- **Escolha:** o trabalho é composto de duas opções.

## Opção 1 — Implementar a Linguagem L

Implementar a linguagem de programação **L**, vista em sala de aula, que possui três comandos:

```
V ← V + 1
V ← V - 1
IF V ≠ 0 GOTO L
```

A linguagem L possui três tipos de variáveis:

- **Entradas:** `Xi`
- **Variáveis locais:** `Zi`
- **Saída:** `Y`

### Execução

O programa deve receber os valores das entradas `Xi` na linha de comando. Por exemplo:

```bash
./seu_programa 10 100 7 8
```

carrega `X1 = 10`, `X2 = 100`, `X3 = 7` e `X4 = 8`.

Também deve existir uma opção que imprime o *snapshot* das variáveis a cada comando executado:

```bash
./seu_programa -v 10 100 7 8
```

Nesse modo, o programa imprime o estado das variáveis após a execução de cada linha de comando.

### Exemplos exigidos

Dar exemplos de execução, como as funções vistas em sala, por exemplo:

- soma de duas variáveis fornecidas como entrada;
- multiplicação de duas variáveis fornecidas como entrada.

## Opção 2 — Implementar uma Máquina de Turing com instrução quádrupla

Implementar uma versão da máquina de Turing vista em sala, com instruções de tamanho quádruplo.

### Instruções

| Instrução | Significado |
|-----------|-------------|
| `qi sj sk ql` | No estado `qi`, ao ler o símbolo `sj`, escreve `sk` e vai para o estado `ql`. |
| `qi sj R ql`  | No estado `qi`, ao ler o símbolo `sj`, move o cabeçote para a **direita** e vai para o estado `ql`. |
| `qi sj L ql`  | No estado `qi`, ao ler o símbolo `sj`, move o cabeçote para a **esquerda** e vai para o estado `ql`. |

### Definições

- O **conjunto de estados** é formado por todos os estados `qi` ou `ql` que aparecem nas instruções.
- O **alfabeto** é formado por todos os símbolos `sj` ou `sk` encontrados nas instruções.
- A fita pode ser considerada "infinita" só de um lado (como um vetor iniciando na posição zero).

### Entrada

A entrada começa com o cabeçote na posição zero, seguido das entradas separadas por um único espaço em branco. Por exemplo:

```
-> BabcBdef
```

é a entrada de um programa com as strings `abc` e `def`. As strings de entrada não contêm espaços em branco.

### Parada e saída

A máquina para quando **não existe** o par `qi sj` no conjunto de instruções. A saída é o que estiver na fita nesse momento.

### Execução passo a passo

A implementação deve mostrar a execução passo a passo, exibindo:

- a instrução a ser executada;
- a posição do cabeçote;
- o estado da fita.

### Considerações: comando `L` com o cabeçote na posição zero

Há três opções de implementação:

1. encerrar o programa (instrução impossível);
2. manter o cabeçote na mesma posição e continuar;
3. deslocar todo o conteúdo da fita uma posição à direita e ter um branco na primeira posição.

## Observações sobre a entrega

1. **Submissão via SIGAA:** fornecer o link do repositório (GitHub/Bitbucket) com o código.
2. **Vídeo explicativo:** fornecer também um link para um vídeo de no máximo **10 minutos**, apresentando o código, descrevendo as linhas e mostrando a execução de exemplos.
3. **Participação:** todos os membros do grupo devem apresentar no vídeo.

---

## Estrutura do diretório

> Escolhida: Maquina de turing

```
.
├── README.md                     
├── .gitignore
├── docs/
│   └── atividade.pdf              
├── src/
│   ├── maquina_turing/            
│       ├── main                   
│       ├── maquina                 
│       └── parser                
├── exemplos/
│   ├── maquina_turing/
│       ├── soma.txt               
│       ├── complemento.txt                 
│       ├── esquerda_pos0.txt                 
│       └── sucessor.txt               
└── testes/                        # Testes das execuções de exemplo
```

# Execução dos Exemplos

## Passo a Passo

1. Abra o terminal na pasta raiz do projeto.
2. Execute o programa utilizando a sintaxe abaixo:

```bash
python -m src.main <caminho/do/arquivo.txt> [entradas...]
```


## Equipe

- Luiz Guilherme Xavier da Silva
- Any Mélani Fernandes Vieira
- Luis Fernando de Sá Amorim

## Vídeo explicativo

