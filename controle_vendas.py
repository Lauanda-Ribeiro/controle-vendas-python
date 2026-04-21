import json

vendas = []

def menu():
    print("\n=== Controle de vendas ===")
    print("1. Registrar venda")
    print("2. Listar vendas")
    print("3. Ver total de vendas")
    print("4. Sair")
    print("5. Deletar venda")

def registrar_venda():
    produto = input("Nome do produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço: "))

    venda = {
        "produto": produto,
        "quantidade": quantidade,
        "preco": preco
    }

    vendas.append(venda)

    salvar_vendas()

    print("Venda registrada com sucesso!")

def listar_vendas():
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return

    print("\n=== Vendas registradas ===")

    for venda in vendas:
        print(f"Produto: {venda['produto']}")
        print(f"Quantidade: {venda['quantidade']}")
        print(f"Preço: {venda['preco']}")
        print("-" * 20)


def calcular_total():
    if len(vendas) == 0:
        print("Nenhuma venda registrada.")
        return
    
    total = 0

    for venda in vendas:
        total += venda['quantidade'] * venda['preco']
    
    print(f"\nTotal de vendas: R$ {total:.2f}")


def salvar_vendas():
    with open("vendas.json", "w") as arquivo:
        json.dump(vendas, arquivo)


def carregar_vendas():
    global vendas
    try:
        with open("vendas.json", "r") as arquivo:
            vendas = json.load(arquivo)
    except FileNotFoundError:
        vendas = []

carregar_vendas()

def deletar_venda():
    if len(vendas) == 0:
        print("Nenhuma venda para deletar.")
        return
    
    print("\n=== Escolha a venda para deletar ===")

    for i, venda in enumerate(vendas):
        print(f"{i} - {venda['produto']} (Qtd: {venda['quantidade']}, preço: {venda['preco']})")

    try:
        indice = int(input("Digite o número da venda: "))
    except ValueError:
        print("Digite um número válido.")
        return

    if 0 <= indice < len(vendas):
        vendas.pop(indice)
        salvar_vendas()
        print("Venda deletada com sucesso!")
    else:
        print("Índice inválido.")  

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        registrar_venda()

    elif opcao == "2":
       listar_vendas()

    elif opcao == "3":
       calcular_total()

    elif opcao == "4":
        print("Saindo...")
        break
    
    elif opcao == "5":
        deletar_venda()

    else:
        print("Opção inválida!")