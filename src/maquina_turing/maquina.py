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