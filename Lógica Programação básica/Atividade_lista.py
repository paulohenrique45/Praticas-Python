menu = """
*************************
* -- Lista de Compras --*
*   (1) Adicionar Item  *
*   (2) Remover Item    *
*   (3) Exibir Lista    *
*   (4) Sair            *
*************************
"""

itens = []
Lista_compras = 0

while Lista_compras != 4:
    print(menu)

    try:
        Lista_compras = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Opção inválida. Por favor, digite um número inteiro.")
        continue

    if Lista_compras not in (1, 2, 3, 4):
        print("Opção inválida. Por favor, digite um número entre 1 e 4.")
    elif Lista_compras == 1:
        item = input("Digite o item que deseja adicionar: ").strip()
        if item:
            itens.append(item)
            print(f"{item} foi adicionado à lista de compras.")
        else:
            print("O item não pode estar vazio.")
    elif Lista_compras == 2:
        item = input("Digite o item que deseja remover: ").strip()
        if item in itens:
            itens.remove(item)
            print(f"{item} foi removido da lista de compras.")
        else:
            print(f"{item} não está na lista de compras.")
    elif Lista_compras == 3:
        if itens:
            print("Lista de Compras:")
            for i, item in enumerate(itens, start=1):
                print(f"{i}. {item}")
        else:
            print("A lista de compras está vazia.")

print("Programa encerrado.")
