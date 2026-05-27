total_hora = int(input("Digite a quantidade de horas: "))
hora = 0
soma = 0

while (hora < total_hora):
    qtd_producao = int(input("Digite o total de peças produzidas: "))
    soma += qtd_producao
    hora += 1

media = soma / total_hora
print("A produção total foi:", soma)
print("A média da produção foi:", media)