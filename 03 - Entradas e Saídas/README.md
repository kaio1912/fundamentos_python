Modulo de Entradas e Saidas de Dados em Python

Este repositorio contem exercicios focados na interacao entre o usuario e a aplicacao, demonstrando a captura de dados inseridos via terminal com a funcao input(), a conversao de tipos de dados (type casting) e a geracao de resultados formatados utilizando a funcao print().

Conceitos Abordados

Entrada de Dados (input()): O comando input pausa a execucao do programa e aguarda a insercao de dados via teclado pelo usuario. O valor retornado por esta funcao e sempre do tipo string (str), independentemente do caractere digitado.

Conversao de Tipos (Casting): Como a entrada padrao retorna texto, e necessario realizar a conversao explicita para tipos numericos (int ou float) antes de realizar qualquer operacao matematica ou logica. Caso contrario, o Python tratara os dados como concatenacao de texto.

Saida Formatada (f-strings): A utilizacao de literais de strings formatadas (f"...") permite interpolar variaveis e expressoes diretamente dentro do texto, alem de suportar especificadores de formatacao (como a restricao de casas decimais em numeros de ponto flutuante).

Codigos do Modulo

1. Captura de Texto Simples

Exemplo basico de solicitacao e exibicao de dados textuais.

nome = input("Digite seu nome: ")
print(f"Ola, {nome}! Seja bem-vindo.")


2. Conversão de Tipos para Operações Matemáticas

Demonstracao da conversao de tipos de dados obtidos via terminal.

idade_texto = input("Digite sua idade: ")
idade = int(idade_texto)

altura = float(input("Digite sua altura (ex: 1.76): "))

print(f"No ano que vem voce tera {idade + 1} anos.")


3. Exemplo Prático: Calculadora de IMC

Aplicacao integrando entrada de dados, conversao e processamento matematico.

print("=== PROGRAMA DE CALCULO DE IMC ===")

# Entradas com casting explicito
nome = input("Digite seu nome: ")
peso = float(input("Digite seu peso em kg (ex: 75.5): "))
altura = float(input("Digite sua altura em metros (ex: 1.75): "))

# Processamento do Indice de Massa Corporal
imc = peso / (altura ** 2)

# Saidas formatadas com restricao de duas casas decimais
print("\n--- RESULTADO ---")
print(f"Colaborador(a): {nome}")
print(f"Seu IMC atual e: {imc:.2f}")


Como Executar

Certifique-se de ter o interpretador do Python 3 instalado em sua maquina.

Abra o terminal integrado no diretorio contendo o script.

Execute o codigo utilizando o comando:

python entradas_e_saidas.py
