import tkinter as tk
import json

vendas = []

def salvar_vendas():
    with open("vendas.json", "w") as arquivo:
        json.dump(vendas,arquivo)

def registrar_venda_interface():
    produto = entrada_produto.get()
    
    try:
       quantidade = int(entrada_quantidade.get())
       preco = float(entrada_preco.get())
    except ValueError:
        print("Digite valores válidos.")
        return

    vendas.append({
        "produto": produto,
        "quantidade": quantidade,
        "preco": preco
    })


    salvar_vendas()
    atualizar_lista()

    # mostrar na tela
    lista_vendas.insert(
        tk.END,
        f"{produto} | Qtd: {quantidade} | R$ {preco}\n"
    )

    # limpar campos
    entrada_produto.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)

def carregar_vendas():
    global vendas
    try:
        with open("vendas.json", "r") as arquivo:
            vendas = json.load(arquivo)
    except FileNotFoundError:
                vendas = []
    
    carregar_vendas()


def atualizar_lista():
    lista_vendas.delete(1.0, tk.END)

    for venda in vendas:
        lista_vendas.insert(
            tk.END,
            f"{venda['produto']} | Qtd: {venda['quantidade']} | R$ {venda['preco']}\n"
        )


janela = tk.Tk()
janela.title("Controle de Vendas")
janela.geometry("500x600")
janela.configure(bg="#f2f2f2")

# Frame bloco organizado
frame_form = tk.Frame(janela, bg="#f2f2f2")
frame_form.pack(pady=10)

# Campo produto
label_produto = tk.Label(frame_form, text="Produto:", bg="#f2f2f2")
label_produto.pack()

entrada_produto = tk.Entry(frame_form)
entrada_produto.pack()

# Campo quantidade
label_quantidade = tk.Label(frame_form, text="Quantidade:", bg="#f2f2f2")
label_quantidade.pack()

entrada_quantidade = tk.Entry(frame_form)
entrada_quantidade.pack()

# Campo preço
label_preco = tk.Label(frame_form, text="Preço:", bg="#f2f2f2")
label_preco.pack()

entrada_preco = tk.Entry(frame_form)
entrada_preco.pack()

frame_lista = tk.Frame(janela, bg="#f2f2f2")
frame_lista.pack(pady=10)

lista_vendas = tk.Text(frame_lista, height=12, width=50)
lista_vendas.pack()

# Botão
botao = tk.Button(
    janela,
    text="Registrar Venda",
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5, 
    command=registrar_venda_interface 
    )
    
botao.pack(pady=10)

atualizar_lista()
janela.mainloop()