"""
======================================================================
Estampas de Componentes para Análise Nodal Modificada (MNA)
----------------------------------------------------------------------

Disciplina : Circuitos Elétricos 2 - Trabalho 1
Exemplo    : Implementação em Python das funções de estampagem
             de elementos de circuito na matriz de admitâncias (Gn)
             e no vetor de correntes (I).

Autores    : Maria Clara Mendonça, Mariana Garcia e Tiago Santos
Data       : 2025.2

Descrição:
    Este código define funções em Python que implementam as 
    estampas (modelos matriciais) de diferentes componentes 
    elétricos para uso em Análise Nodal Modificada (MNA).

    Componentes suportados:
    (a) Resistor
    (b) Transcondutor (fonte de corrente controlada por tensão)
    (c) Fonte de corrente DC independente
    (d) Fonte de tensão DC independente
    (e) Fonte de tensão controlada por tensão
    (f) Fonte de corrente controlada por corrente
    (g) Fonte de tensão controlada por corrente

    Cada função recebe como argumentos os parâmetros do 
    componente (valor, nós de conexão, variáveis extras) 
    e retorna a matriz/vetor atualizados com a estampa do 
    elemento correspondente.

======================================================================
"""

import numpy as np

# Questão 1
# letra a

def estampaResistor(R, noA, noB, Gn):

    Gn[noA,noA] += 1/R
    Gn[noA,noB] -= 1/R
    Gn[noB,noA] -= 1/R
    Gn[noB,noB] += 1/R

    return Gn

# letra b

def estampaTranscondutor(Gm, noA, noB, noC, noD, Gn):

    Gn[noA,noC] += Gm
    Gn[noA,noD] -= Gm
    Gn[noB,noC] -= Gm
    Gn[noB,noD] += Gm

    return Gn

# letra c

def estampaFonteCorrenteIndependente(I, noA, noB, In):

    In[noA] -= I
    In[noB] += I

    return In

# letra d

def estampaFonteTensaoIndependente(V, noA, noB, posX, Gn, In):

    Gn[noA, posX] += 1
    Gn[noB, posX] -= 1
    Gn[posX, noA] -= 1
    Gn[posX, noB] += 1
    In[posX] -= V

    return Gn, In

# letra e

def estampaFonteTensaoTensao(A, noA, noB, noC, noD, posX, Gn):

  Gn[noA,posX] += 1
  Gn[noB,posX] -= 1
  Gn[posX,noA] -= 1
  Gn[posX,noB] += 1
  Gn[posX,noC] += A
  Gn[posX,noD] -= A

  return Gn

# letra f

def estampaFonteCorrenteCorrente(B, noA, noB, noC, noD, posX, Gn):

  Gn[noA,posX] += B
  Gn[noB,posX] -= B
  Gn[noA,posX] += 1
  Gn[noC,posX] -= 1
  Gn[posX,noC] -= 1
  Gn[posX,noD] += 1

  return Gn

# letra g

def estampaFonteTensaoCorrente(Rm, noA, noB, noC, noD, posX, posY, Gn):

  Gn[noA,posY] += 1
  Gn[noB,posY] -= 1
  Gn[noC,posX] += 1
  Gn[noD,posX] -= 1
  Gn[posX,noC] -= 1
  Gn[posX,noD] += 1
  Gn[posY,noA] -= 1
  Gn[posY,noA] += 1
  Gn[posY,posX] += Rm

  return Gn