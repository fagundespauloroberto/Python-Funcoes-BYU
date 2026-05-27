'''
Requisitos do Usuário
Mariana Cardoso, a química responsável, pediu que você criasse um programa com os seguintes requisitos.

Solicitar uma fórmula química ao usuário.
Solicitar a quantidade do composto em gramas ao usuário (ou seja, massa_da_amostra).
Calcular e exibir a massa molar.
Calcular e exibir o número de mols.
Mariana forneceu as seguintes informações:

Um composto ou molécula é descrito por uma lista de elementos que ele contém. O elemento é identificado pelo símbolo do elemento. Se houver mais de um átomo desse elemento, um número representando o número de átomos no composto seguirá o símbolo do elemento. Aqui estão alguns exemplos:
H2O (água) tem 2 átomos de hidrogênio e 1 átomo de oxigênio.
C6H12O6 (glicose) tem 6 átomos de carbono, 12 átomos de hidrogênio e 6 átomos de oxigênio.
Para calcular a massa molar de um composto, tudo o que você precisa fazer é somar a massa de todos os átomos no composto.
Para calcular o número de mols em uma amostra, use a seguinte fórmula:
numero_mols = 
massa_da_amostra
massa_molar
'''

def criar_tabela_periodica():
    tabela_periodica = {
    "Ac": ["Actínio", 227],
    "Ag": ["Prata", 107.8682],
    "Al": ["Alumínio", 26.9815386],
    "Ar": ["Argônio", 39.948],
    }
    return tabela_periodica

def obter_informacoes_elemento(tabela_periodica, simbolo):
    elemento = tabela_periodica.get(simbolo)
    if elemento:
        return f"Elemento: {elemento[0]}, Número Atômico: {elemento[1]}, Massa Atômica: {elemento[2]} u"
    else:
        return "Elemento não encontrado na tabela periódica."
    
def calcular_massa_molar(tabela_periodica, formula):
    massa_molar = 0.0
    for simbolo in formula:
        elemento = tabela_periodica.get(simbolo)
        if elemento:
            massa_molar += elemento[2]
        else:
            return "Elemento não encontrado na tabela periódica."
    return massa_molar  

def main():
    tabela_periodica = criar_tabela_periodica()
    
    simbolo = input("Digite o símbolo do elemento para obter informações: ")
    informacoes = obter_informacoes_elemento(tabela_periodica, simbolo)
    print(informacoes)
    
    formula = input("Digite a fórmula química para calcular a massa molar: ")
    massa_molar = calcular_massa_molar(tabela_periodica, formula)
    print(f"Massa molar de {formula}: {massa_molar:.2f} g/mol") 

if __name__ == "__main__":
    main()

