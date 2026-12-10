BRANCO = "B"
ESTADO_INICIAL = "q1"
MOVIMENTOS = ("R", "L")


def estados_e_alfabeto(instrucoes):
    estados, alfabeto = set(), set()
    for (qi, sj), (acao, ql) in instrucoes.items():
        estados.update((qi, ql))
        alfabeto.add(sj)
        if acao not in MOVIMENTOS:
            alfabeto.add(acao)
    return sorted(estados), sorted(alfabeto)


def montar_fita(entradas):
    fita = [BRANCO]
    for i, entrada in enumerate(entradas):
        if i > 0:
            fita.append(BRANCO)
        fita.extend(entrada)
    return fita


def texto_fita(fita, cabecote=None):
    fim = len(fita)
    while fim > 1 and fita[fim - 1] == BRANCO and (cabecote is None or fim - 1 > cabecote):
        fim -= 1

    celulas = []
    for i in range(fim):
        if i == cabecote:
            celulas.append(f"[{fita[i]}]")
        else:
            celulas.append(fita[i])
    return "".join(celulas)


def executar(instrucoes, fita):
    estado = ESTADO_INICIAL
    cabecote = 0
    passos = 0

    def mostrar_configuracao():
        print(f"  estado: {estado:<6} cabeçote: {cabecote:<4} fita: {texto_fita(fita, cabecote)}")

    print("Configuração inicial:")
    mostrar_configuracao()
    print()

    while True:
        simbolo = fita[cabecote]
        chave = (estado, simbolo)

        if chave not in instrucoes:
            motivo = f"não há instrução para o par '{estado} {simbolo}'"
            break

        acao, proximo = instrucoes[chave]
        passos += 1

        print(f"Passo {passos}: instrução '{estado} {simbolo} {acao} {proximo}' "
              f"(cabeçote na posição {cabecote})")

        if acao == "R":
            cabecote += 1
            if cabecote == len(fita):
                fita.append(BRANCO)

        elif acao == "L":
            if cabecote == 0:
                print("  -> L na posição 0: cabeçote mantido na posição 0")
            else:
                cabecote -= 1

        else:
            fita[cabecote] = acao

        estado = proximo

        mostrar_configuracao()
        print()

    return fita, cabecote, estado, passos, motivo
