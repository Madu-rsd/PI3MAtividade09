while (True):
    idade = int(input("Digite sua idade: "))
    if (idade < 0 or idade > 150) :
       print("Digite um valor entre 0 e 150!")
       continue 
    else: 
        print("Idade válida!")
        break