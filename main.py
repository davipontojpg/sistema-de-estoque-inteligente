import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

import sqlite3
conexao = sqlite3.connect('inventario.db')
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INT PRIMARY KEY,
    nome TEXT NOT NULL,
    quantidade INT NOT NULL,
    preco REAL NOT NULL
)
""")

conexao.commit()

run = True

while run == True: 
    print("Gerênciamento de estoque")

    print("MENU \n")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Listar estoque")
    print("4 - Catalogo de Estoque")
    print("5 - Previsão de estoque")
    print("6 - Sair")

    try:
        option = int(input("Selecione uma opção: "))
    except ValueError:
        print("Escolha um NÚMERO entre 1 a 6")
        continue

    if option == 1:
        item = input("Qual item que deseja adicionar? ")
        item = item.strip().lower()

        try:
            quant = int(input("Quantos itens? "))
        except ValueError:
            print("Informe um valor númerico")
            continue

        try:
            preco = float(input("Qual o valor desde item? "))
        except ValueError:
            print("Informe um valor em Reais.")
            continue
        
        cursor.execute("SELECT quantidade FROM produtos WHERE nome = ?", (item,))
        resultado = cursor.fetchone()
        if resultado is None:
            cursor.execute("INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)", (item, quant, preco))
            print("Item adicionado com sucesso.")
        else:
            nova_quant = resultado[0] + quant
            cursor.execute("UPDATE produtos SET quantidade = ?, preco = ? WHERE nome = ?", (nova_quant, preco, item))
            print("Quantidade e preço atualizados.")
                           
        conexao.commit()
    
    elif option == 2:
        del_op = input("Qual item você deseja excluir? ").strip().lower()
        
        cursor.execute("DELETE FROM produtos WHERE nome = ?", (del_op,))

        if cursor.rowcount == 0:
            print(f"⚠️ Erro: O item '{del_op}' não foi encontrado no estoque.")
        else:
            conexao.commit()
            print(f"✅ Sucesso: '{del_op}' foi removido do sistema.")
        
        conexao.commit()
    elif option == 3:

        cursor.execute("SELECT nome, quantidade, preco FROM produtos")
        produtos_cadastrados = cursor.fetchall()
        if not produtos_cadastrados:
            print("Estoque vazio.")
        else:
            print("\nEstoque Atual:\n")
            for i in produtos_cadastrados:
                nome_prod = i[0]
                quant_prod = i[1]
                preco_prod = i[2]
                print(f"Produto: {nome_prod.capitalize()} | Quantidade: {quant_prod} | Preço: R${preco_prod*quant_prod:.2f}")

    elif option == 4:
        df = pd.read_sql_query("SELECT * FROM produtos", conexao)
        df["valor_total"] = df["quantidade"] * df["preco"]
        print(df)

        df.plot(kind="bar", x = "nome", y = "quantidade", color="skyblue")
        plt.title("Quantidade de itens no estoque")
        plt.xlabel("produtos")
        plt.ylabel("nomes")
        plt.xticks(rotation = 45)
        plt.show()
    
    elif option == 5:
        nome_busca = input("De qual produto você quer prever o estoque? ").strip().lower()
        
        cursor.execute("SELECT quantidade FROM produtos WHERE nome = ?", (nome_busca,))
        resultado = cursor.fetchone()
        
        if resultado is None:
            print("Produto não encontrado!")
        else:
            qtd_atual = resultado[0]
            
            dias = np.arange(1, 31).reshape(-1, 1) 

            historico_vendas = np.linspace(qtd_atual + 50, qtd_atual, 30) + np.random.normal(0, 2, 30)
            
            modelo = LinearRegression()
            modelo.fit(dias, historico_vendas)

            dia_futuro = np.array([[37]])
            previsao = modelo.predict(dia_futuro)
            
            print(f"\nPrevisão de estoque:")
            print(f"Baseado no histórico simulado, daqui a 7 dias você terá aprox. {int(previsao[0])} unidades.")

            plt.figure(figsize=(10, 5))
            plt.scatter(dias, historico_vendas, color='blue', label='Histórico (Simulado)')
            plt.plot(dias, modelo.predict(dias), color='red', label='Tendência (IA)')
            plt.scatter(dia_futuro, previsao, color='green', s=150, label='Previsão (7 dias)')
            plt.xlabel('Dias')
            plt.ylabel('Quantidade')
            plt.title(f'Previsão de Estoque: {nome_busca.capitalize()}')
            plt.legend()
            plt.grid(True)
            plt.show()
        

    elif option == 6:
        print("Até a próxima!")
        run = False
    else:
        print("Opção inválida!")