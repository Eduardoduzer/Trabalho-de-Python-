

import matplotlib.pyplot as plt
from time import sleep

def simulacao():
    nome = input("\nDê um nome para esta simulação: ")
    valor_inicial = float(input("Digite o valor inicial (R$): "))
    aporte_mensal = float(input("Digite o valor mensal a investir (R$): "))
    taxa_mensal = float(input("Digite a taxa de rendimento mensal (%): ")) / 100
    anos = int(input("Por quantos anos deseja investir: "))
    meses = anos * 12

    valor = valor_inicial
    valores = []

    for mes in range(1, meses + 1):
        valor = valor * (1 + taxa_mensal) + aporte_mensal
        valores.append(valor)

    total_investido = valor_inicial + (aporte_mensal * meses)
    rendimento = valor - total_investido

    print("\n===== RESULTADOS =====")
    print(f"Simulação: {nome}")
    print(f"Tempo total: {anos} anos ({meses} meses)")
    print(f"Total investido: R$ {total_investido:,.2f}")
    print(f"Rendimento total: R$ {rendimento:,.2f}")
    print(f"Valor final estimado: R$ {valor:,.2f}")

    return nome, valores

def mostrar_grafico(simulacoes):
    plt.figure(figsize=(10,5))
    for nome, valores in simulacoes:
        plt.plot(valores, label=nome)
    plt.title("Comparativo de Crescimento dos Investimentos")
    plt.xlabel("Meses")
    plt.ylabel("Valor Acumulado (R$)")
    plt.legend()
    plt.grid(True)
    plt.show()

def principal():
    simulacoes = []
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Nova simulação")
        print("2 - Ver gráfico comparativo")
        print("3 - Encerrar programa")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\nIniciando nova simulação...")
            sleep(1)
            simulacao_realizada = simulacao()
            simulacoes.append(simulacao_realizada)

        elif opcao == "2":
            if simulacoes:
                mostrar_grafico(simulacoes)
            else:
                print("\nNenhuma simulação realizada ainda.")

        elif opcao == "3":
            print("\nEncerrando o simulador...")
            sleep(1)
            break

        else:
            print("\nOpção inválida. Tente novamente.")

principal()
