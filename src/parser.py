class ErroPrograma(Exception):
    pass


def carregar_programa(caminho):
    instrucoes = {}

    with open(caminho, encoding="utf-8") as arquivo:
        for num_linha, linha in enumerate(arquivo, start=1):
            linha = linha.split("#", 1)[0].strip()
            if not linha:
                continue

            partes = linha.split()
            if len(partes) != 4:
                raise ErroPrograma(
                    f"linha {num_linha}: esperava 4 campos (qi sj sk/R/L ql), "
                    f"encontrei {len(partes)}: '{linha}'"
                )

            qi, sj, acao, ql = partes
            if sj in ("R", "L"):
                raise ErroPrograma(
                    f"linha {num_linha}: '{sj}' é reservado para movimento "
                    f"e não pode ser símbolo lido"
                )

            chave = (qi, sj)
            if chave in instrucoes:
                raise ErroPrograma(
                    f"linha {num_linha}: já existe instrução para o par "
                    f"'{qi} {sj}' (a máquina deve ser determinística)"
                )

            instrucoes[chave] = (acao, ql)

    if not instrucoes:
        raise ErroPrograma("o programa não possui nenhuma instrução")

    return instrucoes
