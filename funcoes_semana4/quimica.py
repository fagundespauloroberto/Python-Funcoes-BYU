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
        'H': {'nome': 'Hidrogênio', 'numero_atomico': 1, 'massa_atomica': 1.008},
        'He': {'nome': 'Hélio', 'numero_atomico': 2, 'massa_atomica': 4.0026},
        'Li': {'nome': 'Lítio', 'numero_atomico': 3, 'massa_atomica': 6.94},
        'Be': {'nome': 'Berílio', 'numero_atomico': 4, 'massa_atomica': 9.0122},
        'B': {'nome': 'Boro', 'numero_atomico': 5, 'massa_atomica': 10.81},
        # Adicione mais elementos conforme necessário
    }
    return tabela_periodica

def obter_informacoes_elemento(tabela_periodica, simbolo):
    elemento = tabela_periodica.get(simbolo)
    if elemento:
        return f"Elemento: {elemento['nome']}, Número Atômico: {elemento['numero_atomico']}, Massa Atômica: {elemento['massa_atomica']} u"
    else:
        return "Elemento não encontrado na tabela periódica."
    
def calcular_massa_molar(tabela_periodica, formula):
    massa_molar = 0.0
    for simbolo in formula:
        elemento = tabela_periodica.get(simbolo)
        if elemento:
            massa_molar += elemento['massa_atomica']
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

