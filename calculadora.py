import os

while True:
    # Declarações básicas de variáveis
    numero_1 = input('Digite um número: ') #input 1
    numero_2 = input('Digite um número: ') #input 2
    operador = input('Digite o operador (+-/*): ') 

    numeros_validos = None #validador
    num_1_float = 0 #input 1 float
    num_2_float = 0 #input 2 float
    output = 0 #resultado

    try:
        num_1_float = float(numero_1) #str to float
        num_2_float = float(numero_2) #str to float
        numeros_validos = True #inputs validados
    
    except:
        numeros_validos = None #inputs invalidados

    if numeros_validos is None: #looping 
        print('Um ou ambos os números digitados são inválidos')
        continue

    operadores_permitidos = '+-/*'

    if operador not in operadores_permitidos: #validador de operadores com looping
        print('Operador inválido')
        continue #loop

    if len(operador) != 1: #validador de quantidade de operadores com looping
        print('Digite apenas um operador')
        continue #loop
    os.system('cls' if os.name == 'nt' else clear) #limpa o console
    print('Realizando sua conta. Confira o resultado abaixo: ')
    # Blocos de operações
    if operador == '+': # Soma
        output = (num_1_float + num_2_float)
    elif operador == '-': # Subtração
        output = (num_1_float - num_2_float)
    elif operador == '/': # Divisão
        output = (num_1_float / num_2_float)
    elif operador == '*': # Multiplicação
        output = (num_1_float * num_2_float)
    else:
        print('Error')
    print(f'{num_1_float} {operador} {num_2_float} = {output}') # Expressão e resultado
    break
