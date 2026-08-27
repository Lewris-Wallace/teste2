idade = int(input("Coloque sua idade: "))
nome = input("Coloque seu nome: ")

if idade <= 10:
    print(f"Olá, {nome}, percebi que você ainda é uma criança!")
elif idade <= 13:
    print(f"Olá, {nome}, percebi que você ainda é um pré-adolescente!")
else:
    print(f"Olá, {nome}, percebi que você é maior de idade!")