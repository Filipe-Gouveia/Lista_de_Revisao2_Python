#Nome: Filipe Gouveia

'''
from funcoes_revisao02 import *

Email = input("Digite seu email: ")
senha = input("Digite a sennha: ")


print(verificacao(Email, senha))'''

# -----------------------------------------------------------------------
'''
 from funcoes_revisao02 import *

 produto = input("Digite o nome do seu produto: ")
 valor_produto = float(input("Digite o preço do seu produto: "))
 print (desconto(valor_produto))'''

# -------------------------------------------------------------------------
'''
 from funcoes_revisao02 import *

 acao = input('Digite o valor da ação: ')

 verificar_valor (acao)'''

#---------------------------------------------------------------------------
'''
 from funcoes_revisao02 import *

 idade = int(input("Digite sua idade: "))

 verificar_idade(idade)'''

#-----------------------------------------------------------------------------
'''
 from funcoes_revisao02 import *

 altura = float(input("Digite sua altura: "))
 peso = int(input("Digite seu peso: "))

 indice = IMC(altura, peso)
 classificacao(indice)
'''
#--------------------------------------------------------------------------------
''' from funcoes_revisao02 import *
 preco_produto= float(input("Digite o preço do produto: "))

 imposto2(preco_produto)'''
#--------------------------------------------------------------------------------
# Try e except
'''try:
    num1 = int(input("Digite o numerador: "))
    num2 = int(input("Digite o denominador: "))
    resultado = num1 / num2
    print("Resultado:", resultado)
except ValueError:
    print("Letra não é permitida")
except ZeroDivisionError:
    print("Dividir por zero não pode")
'''
'''try:
    from funcoes_revisao02 import dividir

    num1 = int(input("Digite o numerador: "))
    num2 = int(input("Digite o denominador: "))
    dividir(num1, num2)
except ValueError:
    print("Letra não é permitida")
except ZeroDivisionError:
    print("Dividir por zero não pode")'''