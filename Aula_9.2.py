candidato = []
for i in range (5):
    candidato.append ({"Nome": input("Digite o Nome: ")})
    nome = input( "digite o o nome: ")
    data = int(input("Digite a data do seu nascimento (DD/MM/AAAA): "))
    telefone = int(input("Digite o numero do seu telefone: "))
    email = input("Digite oseu email: ")
    formacao = input("Digite a sua Formação: ")
    idade = int("Digite a sua idade: ")
    if idade >=18:
        candidato.append({"nome": nome, "data": data, "telefone": telefone, "email": email, "formação": formacao, "idade": idade})
        #candidato [i]["status"] = "Selecionado"
    else:
        print ("Candidato menor de dezoito anos e não elegível")
        #candidato [i]["status"] = "Descartado"
    print ("\n")
    contador = 1 
    for participantes in candidato:
        print (F"Candidato {contador}:")
        
