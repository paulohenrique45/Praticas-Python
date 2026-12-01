while True:
    
    operador = input("Digite o operador (+-/*)")

    numeros_validos = None

    try:
        numero_1 = int(input("Digite um número"))
        numero_2 = int(input("Digite um número"))
        numeros_validos = True
    except:
        numeros_validos = None


    if numeros_validos is None:
        print("Um ou ambos +os números são inválidos")
        continue

    opereadores_permitidos = '+-/*'

    if operador not in opereadores_permitidos:
        print("Operador inválido.")
        continue

    if len(operador) > 1:
        print("Digite apenas um operador")
        continue

    print("realizando sua operação abaixo: ")

    if operador == "+":
        print(f"{numero_1}{operador}{numero_2} = {numero_1+numero_2}")
    elif operador == "-":
        print(f"{numero_1}{operador}{numero_2} = {numero_1-numero_2}")
    elif operador == "*":
        print(f"{numero_1}{operador}{numero_2} = {numero_1*numero_2}")
    elif operador == "/":
        print(f"{numero_1}{operador}{numero_2} = {numero_1/numero_2}")
    else:
        print("Nunca deveria chegar aqui")

    sair = input("Quer sair? [S]im ").lower().startswith('s')

    if sair is True:
        break 