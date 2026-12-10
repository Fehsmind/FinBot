import csv
from openpyxl import load_workbook
from datetime import datetime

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

def excluir_despesas():
    if len(gastos) == 0:
        print("nenhuma despesa cadastrada")
        return
    i = 1
    for gasto in gastos:
        print(i, "-", gasto["descricao"], "-", gasto["valor"])
        i += 1
    escolha = int(input("Qual numero de despesa deseja excluir; "))
    if escolha < 1 or escolha > len(gastos):
        print("Escolha invalida")
        return
    indice = escolha - 1

    despesa_removida = gastos.pop(indice)
    atualizar_csv()

    print("despesa excluida com sucesso!")
    print(despesa_removida)

def atualizar_csv():
    with open("gastos.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for gasto in gastos:
            writer.writerow([
                gasto["valor"],
                gasto["descricao"],
                gasto["forma"]
            ])


def lancar_planilha(valor, descricao, cartao, data):

    arquivo = "Controle_Financeiro_Mensal_e_Anual.xlsx"

    meses = [
        "Janeiro", "Fevereiro", "Março", "Abril",
        "Maio", "Junho", "Julho", "Agosto",
        "Setembro", "Outubro", "Novembro", "Dezembro"
    ]

    wb = load_workbook(arquivo)

    mes = meses[data.month - 1]
    ws = wb[mes]

    cartoes = {
        "nubank": (65, 79),
        "riachuelo": (84, 98),
        "cartao nu vi": (103, 117),
        "bradesco": (122, 136)
    }

    cartao = cartao.lower().strip()

    if cartao not in cartoes:
        print("Cartão não encontrado!")
        wb.close()
        return

    inicio, fim = cartoes[cartao]

    for linha in range(inicio, fim + 1):

        if ws.cell(linha, 1).value is None:

            ws.cell(linha, 1).value = descricao
            ws.cell(linha, 2).value = data
            ws.cell(linha, 2).number_format = "DD/MM/YYYY"
            ws.cell(linha, 4).value = valor

            wb.save(arquivo)
            wb.close()

            print("Despesa lançada com sucesso!")
            return

    print("Não há espaço disponível para esse cartão.")
    wb.close()

lancar_planilha(
    84.00,
    "Cacau Show",
    "bradesco",
    datetime(2026, 3, 15)
)
carregar_gastos()
while True:

    print("1 - Adicionar despesa")
    print("2 - Listar despesas")
    print("3 - Excluir despesa")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        excluir_despesas()
    elif opcao == "4":
        break


