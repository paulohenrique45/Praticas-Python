try:
    horario = int(input("Digite a hora: "))

    if horario >= 0 and horario <= 11:
        print("Bom dia")
    elif horario >=12 and horario <=17:
        print("Boa Tarde")
    elif horario >=18 and horario <=24:
            print("Boa Tarde")     
    else:
        print("Não conheço essa hora")

except:
    print("valor inválido")