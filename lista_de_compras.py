def lista_compras():
    produtos = []
    proximo_id = 1

    print("=" * 40)
    print("🛒 Bem-vindo à Lista de Compras Simples!")
    print("=" * 40)

    while True:
        # Exibir lista antes do menu
        print("\n--- Lista de Compras ---")
        if len(produtos) == 0:
            print("Nenhum produto na lista.")
        else:
            for p in produtos:
                print("ID:", p["id"],
                      "| Nome:", p["nome"],
                      "| Qtd:", p["quantidade"], p["unidade"],
                      "| Descrição:", p["descricao"])
        print("-" * 40)

        # Menu
        print("A. Adicionar produto")
        print("B. Remover produto")
        print("C. Pesquisar produto")
        print("D. Sair")
        opcao = input("Selecione uma opção ou 'D' para sair: ").upper()

        if opcao == 'D':
            print("Obrigado por utilizar a Lista de Compras Simples!")
            break

        if opcao not in ['A', 'B', 'C', 'D']:
            print("Opção inválida. Tente novamente.")
            continue

        if opcao == 'A':
            nome_do_produto = input("Digite o nome do produto: ")
            if nome_do_produto == "":
                print("O nome do produto não pode ser vazio.")
                continue

            print("\nEscolha a unidade de medida:")
            print("A. Quilograma")
            print("B. Grama")
            print("C. Litro")
            print("D. Mililitro")
            print("E. Unidade")
            print("F. Metro")
            print("G. Centímetro")
            opcao_unidade_de_medida = input("Digite o número da unidade: ").upper()

            if opcao_unidade_de_medida not in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
                print("Opção inválida. Tente novamente.")
                continue

            if opcao_unidade_de_medida == "A":
                unidade_de_medida = "Quilograma"
            elif opcao_unidade_de_medida == "B":
                unidade_de_medida = "Grama"
            elif opcao_unidade_de_medida == "C":
                unidade_de_medida = "Litro"
            elif opcao_unidade_de_medida == "D":
                unidade_de_medida = "Mililitro"
            elif opcao_unidade_de_medida == "E":
                unidade_de_medida = "Unidade"
            elif opcao_unidade_de_medida == "F":
                unidade_de_medida = "Metro"
            else:
                unidade_de_medida = "Centímetro"

            quantidade = float(input("Digite a quantidade (número): "))
            if quantidade < 0:
                print("Quantidade inválida. Tente novamente.")
                continue

            descricao = input("Digite a descrição do produto: ")

            produto = {
                "id": proximo_id,
                "nome": nome_do_produto,
                "unidade": unidade_de_medida,
                "quantidade": quantidade,
                "descricao": descricao
            }
            produtos.append(produto)
            print("Produto", nome_do_produto, "adicionado com sucesso (ID", proximo_id, ")!")
            proximo_id = proximo_id + 1

        elif opcao == 'B':
            id = float(input("Digite o ID do produto a remover: "))
            if id < 0:
                print("ID de produto inválido.")
                continue

            encontrado = False
            for p in produtos:
                if p["id"] == id:
                    produtos.remove(p)
                    print("Produto", p["nome"], "removido com sucesso!")
                    encontrado = True
                    break

            if not encontrado:
                print("Produto não encontrado. Tente novamente")

        else:
            termo = input("Digite o nome ou parte do nome para pesquisar: ").lower()
            resultados = []
            for p in produtos:
                if termo in p["nome"].lower():
                    resultados.append(p)

            if len(resultados) > 0:
                print("\n--- Resultados da Pesquisa ---")
                for p in resultados:
                    print("ID:", p["id"],
                          "| Nome:", p["nome"],
                          "| Qtd:", p["quantidade"], p["unidade"],
                          "| Descrição:", p["descricao"])
                print("Total encontrado:", len(resultados))
            else:
                print("Nenhum produto encontrado. Tente novamente")


lista_compras()
