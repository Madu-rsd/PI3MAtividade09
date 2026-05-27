orcamento = float(input("Digite o valor do seu orçamento: "))
total_gasto = 0
while (True):
    gasto = float(input("Digite o valor do gasto em R$ ou um valor negativo para interromper: "))
    if (gasto < 0):
       break 
    elif (total_gasto + gasto > orcamento):
        break
    else: 
        total_gasto += gasto

sobra = orcamento - total_gasto
print("O total gasto foi:", total_gasto, "R$")
print("O valor que sobrou foi:", sobra, "R$")