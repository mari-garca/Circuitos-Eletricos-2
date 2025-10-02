"""
========================================================
Exemplo de Estampagem de Resistores na Análise Nodal
--------------------------------------------------------

Disciplina : Circuitos Elétricos 2
Exemplo    : Montagem da matriz de condutâncias (Gn) 
             com função de estampagem de resistores.
Autora     : Fernanda Duarte Vilela Reis de Oliveira

Descrição:
    Este código implementa uma função chamada 
    estampaResistor(a, b, R, Gn), que insere a contribuição
    de um resistor entre os nós 'a' e 'b' na matriz nodal Gn.
========================================================
"""


import numpy as np

R1 = 1
R2 = 2
R4 = 4

def estampaResistor(a,b,R,Gn):
    Gn[a,a] = Gn[a,a]+1/R
    Gn[a,b] = Gn[a,b]-1/R
    Gn[b,a] -= 1/R
    Gn[b,b] += 1/R
    return Gn
    

Gn = np.zeros([5,5])

Gn = estampaResistor(0,1,R1,Gn)
Gn = estampaResistor(1,2,R2,Gn)
Gn = estampaResistor(1,3,R4,Gn)

Gn = Gn[1:,1:]