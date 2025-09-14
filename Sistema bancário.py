import locale
from datetime import datetime

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

Menu = """
* Seja bem vindo! Como posso te ajudar hoje? *

[e] Extrato
[s] Saque
[d] Depósito
[q] Sair
"""

saldo = 0
limitesaq = 3
limite_valor_saq = 500
soma_valor_saq =0
nsaque = 0
transacoes = []


def extrato():
    global saldo, transacoes
    print("\n=== Extrato da Conta ===")
    if not transacoes:
        print("Nenhuma movimentação realizada.")
    else:
        for item in transacoes:
            tipo, valor, datahora = item
            if tipo == "Depósito":
                print(f"{tipo:<10} +{locale.currency(valor, grouping=True)}  [{datahora}]")
            elif tipo == "Saque":
                print(f"{tipo:<10} -{locale.currency(valor, grouping=True)}  [{datahora}]")
    print("-" * 40)
    print(f"Saldo atual: {locale.currency(saldo, grouping=True)}\n")


def saque(valorsaq):
    global saldo, nsaque, transacoes, limite_valor_saq, soma_valor_saq
    if nsaque < limitesaq:
        if (limite_valor_saq>=soma_valor_saq) and (limite_valor_saq>= valorsaq):
            if valorsaq <= saldo:
                saldo -= valorsaq
                nsaque += 1
                soma_valor_saq += valorsaq
                datahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                transacoes.append(("Saque", valorsaq, datahora))
                print("\nSaque efetuado com sucesso!")
                print(f"Saldo atual: {locale.currency(saldo, grouping=True)}\n")
                print(f"Você ainda pode sacar {limite_valor_saq-soma_valor_saq}")
            else:
                print("\nErro. Saldo insuficiente para a operação.\n")
        else:
            print("\nErro. Valor limite de saque atingido.\n")
    else:
        print("\nErro. Limite de saques atingido.\n")


def deposito():
    global saldo, transacoes
    valordep = float(input("Digite o valor a ser depositado: R$"))
    saldo += valordep
    datahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    transacoes.append(("Depósito", valordep, datahora))
    print(f"\nDepósito de {locale.currency(valordep, grouping=True)} realizado com sucesso!")
    print(f"Saldo atual: {locale.currency(saldo, grouping=True)}\n")


#----------------
while True:
    print(Menu)
    x = input("Digite sua escolha: ").lower()

    if x == "e":
        extrato()
    elif x == "s":
        try:
            valorsaq = float(input("Digite o valor a ser sacado: R$ "))
            saque(valorsaq)
        except ValueError:
            print("\nValor inválido. Tente novamente.\n")
    elif x == "d":
        try:
            deposito()
        except ValueError:
            print("\nValor inválido. Tente novamente.\n")
    elif x == "q":
        print("\nObrigada. Até a próxima!")
        break
    else:
        print("\nOpção inválida, tente novamente.\n")
