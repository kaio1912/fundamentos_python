print("Olá Mundo!!!")

dicionario = {"nome": "Kaio", "idade": 24, "altura": 1.76, "estudante": True}

print(dicionario.items())
print(dicionario.keys())
print(dicionario.values())

dicionario["nome"] = "Kaio Lopes"
print(dicionario)

dicionario.pop("estudante")

print(dicionario.items())
