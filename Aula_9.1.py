turma = []

for i in range(2):
# o 2 é o numero de alunos que será pedido o exercío final é com 5.
    turma.append({"nome": input("Digite o nome do aluno: ")})
    nota1 = float(input("Digite a primeira notado aluno: "))
    nota2 = float(input("Digite a segunda nota do aluno: "))
    media = (nota1 + nota2)/2
    turma[i]["media"] = media
    if media >= 7:
        turma [i]["status"] = "Aprovado"
    elif media > 5:
        turma [i]["status"] = "Recuperação"
    else:
        turma [i]["status"] = "Reprovado"

#print (turma)
print ("\n")

#printar separadamente o nome, a média e o status de cada aluno?
#print(f"Nome do aluno: {nome}")
#print (f"Média do aluno: {media}")
#print (f"O Status do Aluno é: {status}")

# Meu entender: dicionario dentro do turma, for estático, for com range, não tem vaiavel de fora. Puxa, chamao valor da chave.
#Em um "for i in range(x)" estatico normal o contador i fara literalmente uma contagem 
# comecando do valor 0 para 1 para 2 etc, e assumindo o valor deste numero 
# exemplo: primeiro loop o contador esta em 0, logo o valor da variavel contador i sera 0 
for i in range (3):
    print (f"Nome do {i+1}ª aluno: {turma[i]["nome"]}") 
    print (f"Media do {i+1}ª aluno: {turma[i]["media"]}")
    print (f"O Status do {i+1}ª {turma[i]["status"]}")


#Neste caso o for sera para contar a quantidade de items dentro do objeto "turma" (ou seja contar cada
#dicionario dentro da lista turma) e neste caso o contador "aluno" assumira o valor de cada item do objeto
#lista.
#exemplo: primeiro loop, o contador "aluno" assumira o valor do primeiro item(dicionario) da lista
#for aluno in turma:
#    print (f"Nome do aluno: {aluno["nome"]}")
#    print (f"Media do aluno: {aluno["media"]}")
#    print (f"O Status do Aluno {aluno["status"]}")
# Meu entender, Comentário: o aluno vai virar o contador e percorrer cada itemda lista turma, não é estático. O contador vira um item da lista. Exemplo abaixo printar o contador.
#lista = [1,2,3]
#for item in lista:
#    print(item)
