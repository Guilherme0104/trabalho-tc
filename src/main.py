import argparse
import sys

from .maquina import (
    BRANCO,
    ESTADO_INICIAL,
    executar,
    estados_e_alfabeto,
    montar_fita,
    texto_fita,
)
from .parser import ErroPrograma, carregar_programa


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")

    argumento = argparse.ArgumentParser(
        description="Simulador de Máquina de Turing com instruções quádruplas."
    )
    argumento.add_argument("programa", help="arquivo com as instruções (qi sj sk/R/L ql)")
    argumento.add_argument(
        "entradas",
        nargs="*",
        help="strings de entrada (sem espaços); ficam separadas por B na fita",
    )
    args = argumento.parse_args()

    try:
        instrucoes = carregar_programa(args.programa)
    except (OSError, ErroPrograma) as erro:
        print(f"Erro ao carregar o programa: {erro}", file=sys.stderr)
        sys.exit(1)

    for entrada in args.entradas:
        if BRANCO in entrada:
            print(
                f"Erro: a entrada '{entrada}' não pode conter o branco '{BRANCO}'",
                file=sys.stderr,
            )
            sys.exit(1)

    fita = montar_fita(args.entradas)
    estados, alfabeto = estados_e_alfabeto(instrucoes)

    print("=" * 60)
    print("MÁQUINA DE TURING (instruções quádruplas)")
    print("=" * 60)
    print(f"Instruções : {len(instrucoes)}")
    for (qi, sj), (acao, ql) in instrucoes.items():
        print(f"    {qi} {sj} {acao} {ql}")
    print(f"Estados    : {{{', '.join(estados)}}}")
    print(f"Alfabeto   : {{{', '.join(alfabeto)}}}")
    print(f"Est. inicial: {ESTADO_INICIAL}")
    print(f"Fita inicial: {''.join(fita)}")
    print("=" * 60)
    print()

    fita, cabecote, estado, passos, motivo = executar(instrucoes, fita)

    print("=" * 60)
    print(f"Máquina parou: {motivo}")
    print(f"Passos executados: {passos}")
    print(f"Estado final: {estado}   Cabeçote: {cabecote}")
    print(f"Saída (fita): {texto_fita(fita)}")
    print("=" * 60)


if __name__ == "__main__":
    main()
