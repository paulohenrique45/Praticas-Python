try :
    idade = int(input("Digite a sua idade "))
    print(f"Sua idade é {idade}")

except ValueError:
    print("Valor inválido")