nome = input("Digite seu nome: ")
idade = input("Digite a sua idade: ")

if nome and idade:
    print(f"Seu nome é {nome}")
    print(f"Seu nome invertido é {nome[::-1]}")
    if " " in nome:
        print("O nome contém espaço")
    else:
        print("O nome não contém espaço")

    print(f"Seu nome tem {len(nome)} letras")
    print(f"A primeira letra do seu nome é: {nome[0]}")
    print(f"A última letra do seu nome é: {nome[-1]}")

else:
    print("Erro:digite os valores")
