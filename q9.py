while(True):
    x = int(input(
    "Digite o que deseja fazer:\n"
    "1 - Somar\n"
    "2 - Subtrair\n"
    "3 - Sair\n"
    ))
    if (x == 1):
        num1 = int(input("Digite o primeiro número: "))
        num2 = int(input("Digite o segundo número: "))
        soma = num1 + num2
        print(num1, "+", num2, "=", soma)
    elif (x == 2): 
        num1 = int(input("Digite o primeiro número: "))
        num2 = int(input("Digite o segundo número: "))
        sub = num1 - num2
        print(num1, "-", num2, "=", sub)
    elif (x == 3):
        break
    else:
        print("Digite um número válido!")
        continue