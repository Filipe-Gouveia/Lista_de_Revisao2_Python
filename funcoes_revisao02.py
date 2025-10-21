#Nome: Filipe Gouveia
#=============================================================================================

def verificacao(email, senha):
   if email == 'adm'and senha == 'adm':
    return True
   else:
     return False

# ---------------------------------------------------------------------------------------------
def desconto (valor_produto):
     preco = valor_produto / 10 
     valor_desconto = valor_produto - preco
     return valor_desconto


# ---------------------------------------------------------------------------------------------

def verificar_valor(acao):
    try:
        acao = float(acao)
        if acao > 150.99:
         print ("ação está cara, tome cuidado!")
        else:
           print("ação está barata") 
    except ValueError:
        print("somente números !")

# ------------------------------------------------------------------------------------------------

def verificar_idade (idade):
    if idade >= 18 :
        print("Maior de idade")
    elif idade < 18:
        print("Menor de idade")
#---------------------------------------------------------------------------------------------------

def IMC (altura, peso):
   indice = (peso/(altura ** 2))

   return indice

def classificacao(indice):
   if indice < 18.5:
      print("Abaixo do peso")
   elif indice >= 18.5 and indice < 24.9:
      print("Peso normal")
   else:
      print("Acima do peso")
    
#--------------------------------------------------------------------------------------------------

def imposto2 (preco_produto):
   imposto2 = preco_produto + (preco_produto * 0.15)
   print(imposto2)
   return imposto2

#---------------------------------------------------------------------------------------------------

def dividir(num1, num2):
    resultado = num1 / num2
    print("Resultado: ", resultado)