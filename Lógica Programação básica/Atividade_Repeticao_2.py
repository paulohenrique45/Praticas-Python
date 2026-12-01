nome = input("Digite seu nome")

novo_nome = "*"
contador = 0
while contador < len(nome):
    novo_nome += f"{nome[contador]}*"
    contador +=1


print(novo_nome)
