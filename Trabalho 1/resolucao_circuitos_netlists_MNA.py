"""
======================================================================
Resolução de Circuitos pela Análise Nodal Modificada (MNA)
----------------------------------------------------------------------

Disciplina : Circuitos Elétricos 2 - Trabalho 1
Exemplo    : Implementação em Python da resolução de circuitos 
             descritos por netlists usando as funções de estampagem
             definidas na Questão 1.

Autores    : Maria Clara Mendonça, Mariana Garcia e Tiago Santos
Data       : 2025.2

Descrição:
    Este código utiliza as funções de estampagem de componentes 
    (resistores, fontes independentes e controladas) para montar 
    manualmente a matriz de admitâncias (Gn) e o vetor de correntes (I) 
    a partir de netlists fornecidas.

    Para cada circuito:
        - Define-se o tamanho adequado de Gn e I (zeros).
        - Preenche-se a matriz e o vetor chamando as funções 
          de estampagem para cada componente listado na netlist.
        - Resolve-se o sistema reduzido (retirando o nó terra).
        - Imprime-se o vetor solução (tensões nodais e correntes extras).

Observação:
    A leitura da netlist NÃO é automatizada. O preenchimento é feito 
    manualmente, chamando diretamente as funções de estampagem 
    definidas na Questão 1.

======================================================================
"""
import numpy as np

from estampas_componentes_MNA import (
    estampaResistor,
    estampaTranscondutor,
    estampaFonteCorrenteIndependente,
    estampaFonteTensaoIndependente,
    estampaFonteTensaoTensao,
    estampaFonteCorrenteCorrente,
    estampaFonteTensaoCorrente
)

# Questão 2
# letra a

Gn = np.zeros([3,3])
In = np.zeros([3])

In = estampaFonteCorrenteIndependente(10, 0, 1, In)
Gn = estampaResistor(1, 0, 1, Gn)
Gn = estampaResistor(0.5, 1, 2, Gn)
Gn = estampaResistor(0.5, 0, 2, Gn)

Gn = Gn[1:,1:]
In = In[1:]
e = np.linalg.solve(Gn,In)
print(e)

#letra b

Gn = np.zeros([4,4])
In = np.zeros([4])

In = estampaFonteCorrenteIndependente(10, 0, 1, In)
Gn = estampaResistor(1, 1, 2, Gn)
Gn = estampaResistor(2, 2, 0, Gn)
In = estampaFonteCorrenteIndependente(4, 2, 3, In)
Gn = estampaResistor(2, 3, 0, Gn)
Gn = estampaTranscondutor(4, 1, 3, 1, 2, Gn)

Gn = Gn[1:,1:]
In = In[1:]

e = np.linalg.solve(Gn,In)
print(e)

# letra c

Gn = np.zeros([4,4])
In = np.zeros([4])

Gn = estampaResistor(1, 1, 2, Gn)
Gn = estampaResistor(2, 2, 0, Gn)
Gn, In = estampaFonteTensaoIndependente(10, 0, 1, 3, Gn, In)

Gn = Gn[1:,1:]
In = In[1:]

e = np.linalg.solve(Gn,In)
print(e)

#letra d

Gn = np.zeros([9,9])
In = np.zeros([9])

Gn = estampaResistor(5, 1, 0, Gn)
Gn = estampaResistor(2, 1, 2, Gn)
Gn, In = estampaFonteTensaoIndependente(20, 1, 3, 7, Gn, In)
Gn = estampaResistor(10, 2, 4, Gn)
Gn = estampaResistor(2, 3, 4, Gn)
Gn = estampaResistor(1, 4, 6, Gn)
Gn = estampaTranscondutor(1, 0, 5, 6, 4, Gn)
Gn = estampaFonteTensaoTensao(2, 6, 5, 2, 4, 8,Gn)
Gn = estampaResistor(2, 3, 5, Gn)
Gn = estampaResistor(4, 3, 0, Gn)

Gn = Gn[1:,1:]
In = In[1:]

e = np.linalg.solve(Gn,In)
print(e)

# letra e

Gn = np.zeros([9,9])
In = np.zeros([9])

Gn = estampaResistor(2, 1, 0, Gn)
Gn = estampaResistor(4, 1, 2, Gn)
Gn = estampaResistor(1, 2, 3, Gn)
Gn = estampaResistor(2, 3, 6, Gn)
Gn = estampaResistor(4, 4, 5, Gn)
In = estampaFonteCorrenteIndependente(10, 0, 5, In)
Gn = estampaFonteCorrenteCorrente(2, 1, 3, 4, 2, 7, Gn)
Gn = estampaFonteTensaoTensao(4, 2, 0, 3, 6, 8, Gn)

Gn = Gn[1:,1:]
In = In[1:]

e = np.linalg.solve(Gn,In)
print(e)

# letra f

Gn = np.zeros([11,11])
In = np.zeros([11])

Gn = estampaResistor(1, 1, 3, Gn)
Gn, In = estampaFonteTensaoIndependente(10, 3, 0, 7, Gn, In)
Gn = estampaResistor(2, 1, 2, Gn)
Gn = estampaResistor(4, 2, 3, Gn)
Gn = estampaFonteTensaoCorrente(2, 1, 4, 5, 6, 8, 9, Gn)
Gn, In = estampaFonteTensaoIndependente(20, 2, 5, 10, Gn, In)
Gn = estampaResistor(1, 3, 6, Gn)
Gn = estampaResistor(4, 4, 0, Gn)
Gn = estampaResistor(1, 4, 5, Gn)
Gn = estampaResistor(2, 5, 0, Gn)
Gn = estampaResistor(4, 6, 0, Gn)

Gn = Gn[1:,1:]
In = In[1:]

e = np.linalg.solve(Gn,In)
print(e)