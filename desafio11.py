produto = {"Produto":"Computador", "Preço": [1500] }

while True:
    escolha = input("Qual produto você deseja saber o preço?")
    if escolha in produto["Produto"]:
        print(f"{produto["Produto"]} custa {produto["Preço"]}")
    else:
        print("Produto não encontrado")