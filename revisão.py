nome = input("Digite seu nome: ")
numero = int(input("Digite um número: "))

if numero > 1:
    for i in range(numero):
        print(f"Olá {nome}")
else:
    print("Número não é maior que 2.")