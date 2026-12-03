import sys

class Calculadora:
    def __init__(self):
        self.menu()

    def menu(self):
        operacoes = ["Adição", "Subtração", "Multiplicação", "Divisão", "Sair"]
        texto = "CALCULADORA PYTHON"
        while True:
            print("=" * 30)
            print(texto.center(30))
            print("=" * 30)
            for i, v in enumerate(operacoes):
                if v == "Sair":
                    print(f"[0] {v}")
                else:
                    print(f"[{i + 1}] {v}")
            print("=" * 30)
            self.operacoes_aritmeticas()


    def operacoes_aritmeticas(self):
        while True:
            while True:
                try:
                    opcao = int(input("Escolhe uma operação: "))
                    break
                except ValueError:
                    print("\033[31mESCOLHA UMA OPÇÃO VALIDA\033[0m")
            if opcao in (1, 2, 3, 4):
                while True:
                    n1 = self.ler_numero("Digite o primeiro número: ")
                    n2 = self.ler_numero("Digite o segundo número: ")
                    print("=" * 30)
                    if opcao == 1:
                        resp = n1 + n2
                        self.exibir_resultado(resp)
                        return breakpoint
                    elif opcao == 2:
                        resp = n1 - n2
                        self.exibir_resultado(resp)
                        return breakpoint
                    elif opcao == 3:
                        resp = n1 * n2
                        self.exibir_resultado(resp)
                        return breakpoint
                    elif opcao == 4:
                        try:
                            resp = n1 / n2
                            self.exibir_resultado(resp)
                            return breakpoint
                        except ZeroDivisionError:
                            print("\033[31mNÃO É POSSÍVEL DIVIDIR POR ZERO\033[0m")
            elif opcao == 0:
                return sys.exit(0)
            else:
                print("\033[31mESCOLHA UMA OPÇÃO VALIDA\033[0m")


    def exibir_resultado(self, resp):
        if resp.is_integer():
            resultado = int(resp)
        else:
            resultado = f"{resp:.2f}"
        print(f"RESULTADO: {resultado}")


    def ler_numero(self, mensagem):
        while True:
            try:
                return float(input(f"{mensagem}"))
                break
            except ValueError:
                print("\033[31mESCOLHA UMA OPÇÃO VALIDA\033[0m")