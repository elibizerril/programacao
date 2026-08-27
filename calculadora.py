
contador = 0

while contador == 0 :
    #primeiro valor
    n1 = float(input("Iserir o primeiro valor: "))
    # Operação
    op = input("Inserir a Operação desejada: *, /, +, -: ")
    # Segundo valor
    n2 = float(input("Iserir o segundo valor: "))
    
    
    if op == "*":
        resultado = n1 * n2
    elif op == "/":
        resultado = n1 / n2
    elif op == "+":
        resultado = n1 + n2 
    elif op == "-":
        resultado = n1 - n2 
    else:
        print("Operação inválida!")
        resultado = 0
    
    print(f"O resultado da operação {n1} {op} {n2} é: {resultado}")

    contador = int(input("Deseja continuar? 0 qualquer outro numero para sair:  "))
