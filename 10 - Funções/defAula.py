def mensagem(msg):
    linha()
    print(msg)
    linha()

def soma(a, b):
    s = a + b
    print(s)

def contador(*num):   
    tam = len(num)
    somaTotal = sum(num)
    print(f'Recebi os valores {num} e são do tipo {type(num)}, o tamanho da tupla é {tam} e a soma total é {somaTotal}')


def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1
    print(lst)

#Exercício 96
def ctrlTerrenos():
    print("Controle de Terrenos")
    print("-" * 30)

def calcuoloTerreno(larg, comp):
    area = larg * comp
    print(f'A área do terreno {larg}x{comp} é de {area}m²') 
#Exercício 96


#Exercício 97
def linhaStringLen(msg):
    tam = len(msg) + 4
    print("-" * tam)
    print(f"  {msg}")
    print("-" * tam)
#Exercício 97