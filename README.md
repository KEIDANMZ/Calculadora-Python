# Calculadora Python

Uma calculadora simples em Python executada pelo terminal. O projeto apresenta um menu interativo para realizar as quatro operações aritméticas básicas: adição, subtração, multiplicação e divisão.

## Funcionalidades

- Adição
- Subtração
- Multiplicação
- Divisão
- Validação de opções do menu
- Validação de números digitados pelo usuário
- Rejeição de valores não finitos (`inf` e `nan`)
- Tratamento de divisão por zero
- Exibição de resultados com até 12 dígitos significativos
- Encerramento pela opção **Sair**
- Tratamento de interrupções de execução

## Requisitos

- Python 3
- Terminal ou prompt de comando compatível com entrada e saída padrão

A aplicação não utiliza bibliotecas externas.

## Como executar

No diretório do projeto, execute:

```bash
python main.py
```

Após iniciar o programa, escolha uma operação no menu:

```text
[1] Adição
[2] Subtração
[3] Multiplicação
[4] Divisão
[0] Sair
```

Em seguida, informe os dois números solicitados.

Exemplo:

```text
Escolhe uma operação: 1
Digite o primeiro número: 12
Digite o segundo número: 8
RESULTADO: 20
```

## Estrutura do projeto

```text
Calculadora/
├── main.py
├── operacoes.py
├── README.md
└── .gitignore
```

- `main.py`: ponto de entrada da aplicação.
- `operacoes.py`: contém a classe `Calculadora`, o menu e as operações aritméticas.
- `README.md`: informações sobre instalação, execução e uso.
- `.gitignore`: regras de arquivos e diretórios ignorados pelo Git.

## Organização do código

A aplicação cria uma instância da classe `Calculadora` a partir do arquivo `main.py`.

A classe `Calculadora`, definida em `operacoes.py`, é responsável por:

- Exibir o menu;
- Ler e validar as opções;
- Solicitar os números;
- Executar a operação escolhida;
- Formatar e exibir o resultado;
- Tratar erros matemáticos;
- Encerrar o programa pela opção correspondente.