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