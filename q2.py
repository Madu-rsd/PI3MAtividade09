n = int(input("Digite um número inteiro positivo: "))
soma = 0
x = 0

while (x < n):
    x += 1
    soma += x

    if x < n:
        print(x, end=" + ")
    else:
        print(x, end=" = ")

print(soma)