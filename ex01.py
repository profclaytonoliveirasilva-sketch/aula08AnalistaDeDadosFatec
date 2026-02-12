def dividir(a,b):
    try:
        resultado = float(a) / float(b)
    except ZeroDivisionError:
        print("Erro: Não pode dividir por zero")
    except ValueError:
        print("Erro: Tipo de dado inválido")
    else:        
        print(f"O resultado da divisão é: {resultado}")
    finally:        
        print("Operação de divisão concluída.")

num1 = input("Digite o primeiro número: ")
num2 = input("Digite o segundo número: ")
dividir(num1, num2)
