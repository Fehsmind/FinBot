import csv


gastos = []

def adicionar():#função para adicionar uma despesa
    valor = float(input("Quanto voce gastou? R$" ))
    descricao = input("Onde voce gastou? ")
    forma = input("Qual foi a forma de pagamento? (dinheiro/cartao) ")

    gasto = {
        "valor": valor,
        "descricao": descricao,
        "forma": forma
    }

    gastos.append(gasto)
    salvar_gastos(gasto)
    print("Despesa cadastrada")

def listar():#função para listar as despesas
    if len(gastos) == 0:
        print("Nenhuma despesa cadastrada")
    else:
        for gasto in gastos:
            print(f"Valor: R${gasto['valor']:.2f}, Descrição: {gasto['descricao']}, Forma de pagamento: {gasto['forma']}")
            print("-----------------------------")

def salvar_gastos(gasto):#função para salvar as despesas em um arquivo csv
    with open("gastos.csv", "a", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)

        writer.writerow([
            gasto["valor"],
            gasto["descricao"],
            gasto["forma"]
        ])

def carregar_gastos():#função para carregar as despesas do arquivo csv
    try:
        with open("gastos.csv", "r", newline="", encoding="utf-8") as arquivo:
            reader = csv.reader(arquivo)
            for linha in reader:
                gasto = {
                    "valor": float(linha[0]),
                    "descricao": linha[1],
                    "forma": linha[2]
                }
                gastos.append(gasto)
    except FileNotFoundError:
        print("Arquivo de despesas não encontrado. Nenhuma despesa carregada.")

carregar_gastos()
while True:

    print("1 - Adicionar despesa")
    print("2 - Listar despesas")
    print("3 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        break


