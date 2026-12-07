import sys
import math


class Calculadora:
    def __init__(self):
        pass

    def menu(self):
        while True:
            operacoes = ["Adição", "Subtração", "Multiplicação", "Divisão", "Sair"]
            texto = "CALCULADORA PYTHON"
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
            try:
                opcao = int(input("Escolhe uma operação: "))
                if opcao == 0:
                    return sys.exit(0)
                elif opcao in (1, 2, 3, 4):
                    n1 = self.ler_numero("Digite o primeiro número: ")
                    n2 = self.ler_numero("Digite o segundo número: ")
                    print("=" * 30)
                    if opcao == 1:
                        resp = self.somar(n1, n2)
                        self.exibir_resultado(resp)
                        return
                    elif opcao == 2:
                        resp = self.subtrair(n1, n2)
                        self.exibir_resultado(resp)
                        return
                    elif opcao == 3:
                        resp = self.multiplicar(n1, n2)
                        self.exibir_resultado(resp)
                        return
                    elif opcao == 4:
                        try:
                            resp = self.dividir(n1, n2)
                            self.exibir_resultado(resp)
                            return
                        except ZeroDivisionError:
                            print("\033[31mNÃO É POSSÍVEL DIVIDIR POR ZERO\033[0m")
                            return
                else:
                    print("\033[31mESCOLHA UMA OPÇÃO VALIDA\033[0m")
            except ValueError:
                print("\033[31mESCOLHA UMA OPÇÃO VALIDA\033[0m")


    def exibir_resultado(self, resp):
        if math.isfinite(resp):
            resultado = f"{resp:.12g}"
            print(f"RESULTADO: {resultado}")
        else:
            print("\033[31mERRO: RESULTADO FORA DOS LIMITES NUMÉRICOS DA CALCULADORA\033[0m")


    def ler_numero(self, mensagem):
        while True:
            try:
                numero = float(input(f"{mensagem}"))
                if math.isfinite(numero):
                    return numero
                else:
                    print("\033[31mDIGITE UM NÚMERO FINITO\033[0m")
            except ValueError:
                print("\033[31mDIGITE UM NÚMERO VÁLIDO\033[0m")


    def somar(self, n1, n2):
        return n1 + n2


    def subtrair(self, n1, n2):
        return n1 - n2


    def multiplicar(self, n1, n2):
        return n1 * n2


    def dividir(self, n1, n2):
        return n1 / n2