print("Olá Mundo!!!")

nome = str(input("Digite seu nome: "))
idade = int(input("Digite sua idade: "))

if idade >= 18:
    CNH = int(input("Você possui CNH? (Digite 1 Para sim/0 Para não): "))
else:
    CNH = 0

if CNH == 1:
    possuiCNH = True
else:
    possuiCNH = False

if idade >= 18:
    if possuiCNH == True:
        print(f"Olá {nome}, você tem {idade}, já é um adulto e possui CNH.")
    else:
        print(f"Olá {nome}, você tem {idade}, já é um adulto, mas não possui CNH.")
elif idade > 14 and idade < 18:
    print(f"Olá {nome}, você tem {idade} anos e ainda é um adolescente.")
else: 
    print(f"Olá {nome}, você tem {idade} anos e ainda é uma criança.")
