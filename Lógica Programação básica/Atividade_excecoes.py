
try:
    numero = int(input("Digite um número inteiro: "))

    if numero % 2 == 0:
        print("Número Par")
    else:
        print("Número Impar")

except:
    print("Numero Inválido: Digite um valor inteiro")