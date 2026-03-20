preço = float(input("Diga o preço do produto"))
desconto = 50

descontado = preço * (desconto/100)

final_price = preço - descontado

print(f"Preço final: {final_price}")
