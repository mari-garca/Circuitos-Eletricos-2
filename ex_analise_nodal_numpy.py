"""
========================================================
Exemplo de Análise Nodal com Python e NumPy
--------------------------------------------------------

Disciplina : Circuitos Elétricos 2
Exemplo    : Resolução de sistema de equações 
             pelo método das correntes de nó (Análise Nodal).
Autora     : Fernanda Duarte Vilela Reis de Oliveira

Descrição:
    Este código utiliza a biblioteca NumPy para resolver
    um sistema linear obtido a partir da análise nodal de
    um circuito resistivo com fonte de corrente e condutância.
    
    O sistema de equações é representado pela matriz de 
    condutâncias (Gn) e pelo vetor de correntes (I).
    O vetor solução (e) corresponde às tensões nodais.
========================================================
"""

import numpy as np

R1 = 2
R2 = 1
R3 = 2
G = -4
I1 = 5

Gn = np.array([[   1/R1,       -1/R1,         0],\
               [-1/R1-G, 1/R1+1/R2+G,     -1/R2],\
               [      0,       -1/R2, 1/R2+1/R3]])

I = np.array([[-I1],\
                [0],\
                [0]])

e = np.linalg.solve(Gn,I)
print(e)

e2 = np.linalg.inv(Gn).dot(I)
print(e2)

e3 = np.linalg.inv(Gn)@I
print(e3)


I = np.array([-I1,0,0])

e4 = np.linalg.inv(Gn)@I
print(e4)