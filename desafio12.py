boletim = []

for i in range(3):
    nome = input("Diga o nome do aluno: ")
    idade = input("Diga a idade do aluno: ") 
    notas = []
    for i in range (3):
        nota = float(input(f"Digite a nota {i+1}: "))
        notas.append(nota)

    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": notas
    }

    boletim.append(aluno)


for aluno in boletim:
    media = sum(aluno["notas"]) / len(aluno["notas"])
    print(f"Aluno> {aluno['nome']} | Média: {media:.2f}")