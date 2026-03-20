senha = "python"

while True:
    tentativa = input("Qual é a senha?")

    if tentativa == senha:
        print("Você acertou a senha")
        break

    else:
        print("Senha errada")
