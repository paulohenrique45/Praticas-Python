import os


print("""
#########################
#  Jogo Palavra Secreta #
#   Digite uma letra    #
#########################
""")


palavra_secreta = "ATA"
contador_tentativa = 0
letras_acertadas = ""

while True:
    letra = input("Digite a letra...")
    verificacao_palavra = letra.upper()

    if len(verificacao_palavra)>1:
        print("Digite apenas uma palavra")
        continue

    if verificacao_palavra in palavra_secreta:
        letras_acertadas += verificacao_palavra
        
    palavra_formada = ""
    for letra_secreta in palavra_secreta:
        if letra_secreta in letras_acertadas:
            palavra_formada += letra_secreta
        else:
           palavra_formada +="*"

    print(f"palavra formada: {palavra_formada}")

    if palavra_formada == palavra_secreta:
        os.system("cls")
        print("\n\nVocê ganhou!! Parabéns")
        print(f"A palavra era: {palavra_secreta}")
        print(f"Número de Tentativas: {contador_tentativa}\n")
        contador_tentativa = 0
        letras_acertadas = ""
        
    contador_tentativa +=1
