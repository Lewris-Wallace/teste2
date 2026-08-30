idade = int(input("Coloque sua idade: "))
nome = input("Coloque seu nome: ")

if idade <= 10:
    print(f"Olá, {nome}, percebi que você ainda é uma criança!")
elif idade <= 13:
    print(f"Olá, {nome}, percebi que você ainda é um pré-adolescente!")
elif idade <= 16:
    print(f"Olá, {nome}, você é um jovem!")
else:
    print(f"Olá, {nome}, percebi que você é maior de idade!")