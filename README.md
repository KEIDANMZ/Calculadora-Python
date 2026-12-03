# Calculadora Python

Uma calculadora simples em Python executada pelo terminal. O projeto apresenta um menu interativo para realizar as quatro operações aritméticas básicas: adição, subtração, multiplicação e divisão.

## Funcionalidades

- Adição
- Subtração
- Multiplicação
- Divisão
- Validação de opções do menu
- Validação de números digitados pelo usuário
- Tratamento de divisão por zero
- Exibição de resultados inteiros sem casas decimais
- Exibição de resultados decimais com duas casas decimais
- Encerramento seguro pela opção **Sair**

## Requisitos

- Python 3
- Terminal ou prompt de comando compatível com entrada e saída padrão

O projeto não utiliza bibliotecas externas.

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
- Encerrar o programa pela opção correspondente.