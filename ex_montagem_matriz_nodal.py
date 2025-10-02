"""
========================================================
Exemplo de Montagem da Matriz de Condutâncias (Gn)
--------------------------------------------------------

Disciplina : Circuitos Elétricos 2
Exemplo    : Construção passo a passo da matriz nodal 
             a partir das ligações dos resistores.
Autora     : Fernanda Duarte Vilela Reis de Oliveira

Descrição:
    Este código demonstra como montar a matriz de 
    condutâncias nodais (Gn) de um circuito elétrico 
    a partir dos valores de resistores conectados 
    entre diferentes nós. 
========================================================
"""

import numpy as np

R1 = 1
R2 = 2
R4 = 4

Gn = np.zeros([5,5])

Gn[0,0] = Gn[0,0] + 1/R1
Gn[0,1] = Gn[0,1] - 1/R1
Gn[1,0] = Gn[1,0] - 1/R1
Gn[1,1] = Gn[1,1] + 1/R1

Gn[1,1] = Gn[1,1] + 1/R2
Gn[1,2] = Gn[1,2] - 1/R2
Gn[2,1] = Gn[2,1] - 1/R2
Gn[2,2] = Gn[2,2] + 1/R2

Gn[1,1] = Gn[1,1] + 1/R4
Gn[1,3] = Gn[1,3] - 1/R4
Gn[3,1] = Gn[3,1] - 1/R4
Gn[3,3] = Gn[3,3] + 1/R4

Gn = Gn[1:,1:]