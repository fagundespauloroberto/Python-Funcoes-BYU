'''
Escreva um programa que receba do usuário informações sobre um pneu, em seguida calcule e exiba o volume do pneu. 
Registre também os dados em um arquivo de texto (log).
Solicite ao usuário a largura do pneu em mm.              OK
Solicite ao usuário a proporção.                          OK 
Solicite ao usuário o diâmetro da roda em polegadas.      OK
Calcule e exiba o volume do pneu com duas casas decimais. OK
Registre as informações em um arquivo de texto (log).     OK
data atual (NÃO inclua a hora)                            OK

largura do pneu                                              
proporção do pneu
diâmetro da roda
volume do pneu (arredondado para duas casas decimais)
'''
import math
from datetime import datetime
import os

w = int(input('Digite a largura do pneu em mm (por exemplo: 205): 185 '))
a = int(input('Digite a proporção do pneu (por exemplo: 60): 50 '))
d = int(input('Digite o diâmetro da roda em polegadas (por exemplo: 15): 14 '))

pi = math.pi    
v = (pi * (w**2) * a * (w * a + 2540 * d)) / (10**10)
print(f'O volume aproximado é de  {v:.2f} litros')

agora = datetime.now()
data = agora.strftime("%d/%m/%Y") #formatando a data
print(f'Data {data}') #confirmando a data apresentada

with open("volumes.txt", "a") as arquivo:
    linha = f"Parâmetros: Largura={w}, Proporção={a}, Diâmetro={d}, Data={data} | Resultado: {v:.2f}\n"
    arquivo.write(linha)
    print('Registro gerado com sucesso.')
    
caminho_atual = os.getcwd() #para apresentar o caminho do arquivo, já que não definimos o mesmo...
print(f"O seu arquivo de log está salvo em: {caminho_atual}")