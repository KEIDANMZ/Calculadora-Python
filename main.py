from operacoes import Calculadora


def main():
    c1 = Calculadora()
    try:
        c1.menu()
    except KeyboardInterrupt:
        print("\033[33mEXECUÇÃO INTERROMPIDA PELO USUÁRIO\033[0m")
    except EOFError:
        print("\033[33mFLUXO DE ENTRADA ENCERRADO\033[0m")


if __name__ == "__main__":
    main()