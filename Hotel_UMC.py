#informativo 
#atividade hotel UMC

import os

os.system("cls")

print('*seja bem vindo ao HOTEL UMC')
print("|------------------------ TABELA DE VALORES ------------------------|")
print("|Quantidade de pessooas    tipo de quarto 01    tipo de quarto 02   |")
print("|1                                20                  24            |")
print("|2                                28                  34            |")
print("|3                                35                  42            |")
print("|4                                42                  50            |")
print("|5                                48                  57            |")
print("|6                                53                  63            |")
print("|-------------------------------------------------------------------|")
#entrada de dados
nome = input("nome:")
print(f"olá {nome} seja bem vindo a nosso site")
pss=  int(input("quantas pessoas iram se hospedar?"))
while pss <1 or pss >6:
    print("digite um numero do 1 ao 6")
    pss = int(input("coloque a quantidade de pessoa certas: "))
nome= input("coloque o nome da segunda pessoa")
if nome == 2 and pss ==2:
    print("digite o nome do hospedi: ")
elif nome == 3 and pss == 3:
    print("digite o nome da terceira pesssoa")
tipo= int(input("qual o tipo de quarto voce deseja?"))
while tipo <1 or tipo >2:
    print("digite um numero do 1 ao 2")
    tipo= int(input("qual o tipo de quarto voce deseja?"))
dia = int(input("quantos dias voce deseja se hospedar?"))
valor = int(float())
if pss == 1 and tipo ==1:
    valor=20*dia
    print(f"o valor do quarto:{valor}")
elif pss == 1 and tipo ==2:
    valor=24*dia
    print(f"o valor total ficará em:{valor}")
elif pss== 2 and tipo==1:
    valor=28*dia
    print(f"o valor total ficará em:{valor}")
elif pss==2 and tipo==2:
    valor = 34*dia
    print(f"o valor total ficara em:{valor}")

elif pss== 3 and tipo==1:
    valor = 35*dia
    print(f"o valor total ficara em:{valor}")
elif pss==3 and tipo==2:
    valor = 42*dia
    print(f"o valor total ficara em:{valor}")

elif pss== 4 and tipo == 1:
    valor = 42*dia
    print(f"o valor total ficara em:{valor}")
elif  pss== 4 and tipo == 2:
    valor = 50*dia
    print(f"o valor total ficara em:^{valor}")

elif pss== 5 and tipo == 1:
    valor = 48*dia
    print(f"o valor total ficara em:{valor}")
elif pss== 5 and tipo == 2:
    valor = 57*dia
    print(f"o valor total ficara em:{valor}")

elif pss== 6 and tipo ==1:
    valor = 53*dia
    print(f"o calor total ficara em:{valor}")
elif pss== 6 and tipo ==2:
    valor = 63*dia
print(f"sua reserva ficou no valor de R${valor}")
print("qual a forma de pagamento?")
print('''     
__________________________________     
|       formas de pagamento      |
|________________________________|
|      *A VISTA NO CARTÃO (1)    | 
|      *CREDITO 2X  (2)          |
|      *CREDITO 3X  (3)          |
|________________________________|
      ''')
#pagamento

pag = float(input('QUAL O METODO DE PAGAMENTO:'))
while pss <1 or pag >3:
    print("digite um numero do 1 ao 3")
    pag = float(input('coloque a opção certa:'))
if pag == 1 and valor:
    print("o valor sera pago na entrada")
elif pag == 2 and valor:
    pag = valor/ 2
    print("o valor da parcela ficou de R${:.2f}".format(pag))
else: 
    pag == 3 and valor 
    pag = valor/ 3
    print("o valor da parcela ficou de R${:.2f}".format(pag))

print(f''' 
      
 ____________________________________________________________   
|               *EXTRATO DE RESERVA DO HOTEL UMC*            |
|____________________________________________________________|
|  *PREZADO {nome}! sua compra ficou no valor de:R$ {valor}  |
|____________________________________________________________|
|   *PARA {pss} HOSPEDIS, NA COMADAÇÃO {tipo}.               |
|____________________________________________________________|
|   *HOTEL UMC AGRADESCE SUA RESERVA,                        |
|____________________________________________________________|
|   *ESTAMOS ANCIOSO PARA SUA CHEGADA                        |
|____________________________________________________________|
''')