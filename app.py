Menu = int(input("Digite um valor (de 1 a 3)"))

match Menu: 
    case 1: 
        print ("Pizza")
    case 2:
        print ("Sushi")
    case 3:
        print ("Salada")
    case _:
        print ("Opção Inválida")