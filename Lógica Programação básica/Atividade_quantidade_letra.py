frase = 'O python é linguagem de programação'\
'multipradigma. ' \
"Python foi criado por guido van Rossum."

i = 0
qtd_apareceu_mais_vezes = 0
letra_apareceu_mais_vezes = ""

while i < len(frase):
    letra_atual = frase[i]

    if letra_atual == " ":
        i +=1
        continue

    repeticao_letras = frase.count(letra_atual)

    if qtd_apareceu_mais_vezes < repeticao_letras:
        qtd_apareceu_mais_vezes = repeticao_letras
        letra_apareceu_mais_vezes = letra_atual
    i+=1

print(f"{letra_apareceu_mais_vezes} = {qtd_apareceu_mais_vezes}")
    

    
