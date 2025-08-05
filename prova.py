nome=str(input("Digite seu nome: "))
peso=float(input("Digite seu peso: "))
altura=float(input("Digite sua altura: "))
print("Olá {:~^10}, seja bem vindo a o progrma de IMC!".format(nome))
print("Seu peso informado é {} e sua altura de {}".format(peso,altura))

IMC= peso/(altura*altura)
print("Seu IMC equilvale a", IMC )
if IMC <18.5:
    print("{} seu IMC equivale a {}, e seu rank é abaixo do peso".format(nome,IMC))
elif IMC <= 24.9:
    print("{} seu IMC equivale a {}, e seu rank é peso normal".format(nome,IMC))
elif IMC <=29.9:
    print("{} seu IMC equivale a {}, e seu rank é sobrepeso".format(nome,IMC))
elif IMC <=34.9:
    print("{} seu IMC equivale a {}, e seu rank é obesidade grau I".format(nome,IMC))
elif IMC <= 39.9:
    print("{} seu IMC equivale a {}, e seu rank é obesidade grau II".format(nome,IMC))
elif IMC >= 40.0:
    print("{} seu IMC equivale a {}, e seu rank é obesidade grau III".format(nome,IMC))
else:
    print("Transcreva dados verdadeiros")
