"""
======================================================================
Estampas de Componentes Arbitrários em Análise Nodal Modificada (MNA)
----------------------------------------------------------------------

Disciplina : Circuitos Elétricos 2 - Trabalho 1
Exemplo    : Definição de funções em Python para estampagem de 
             componentes arbitrários com múltiplos terminais.

Autores    : Maria Clara Mendonça, Mariana Garcia e Tiago Santos
Data       : 2025.2

Descrição:
    Este código implementa a estampagem de dois componentes
    arbitrários de seis terminais (a, b, c, d, e, f) em um
    sistema de equações baseado na Análise Nodal Modificada.

    Componente (a):
        - Equações:
            i_ab = k1*v_cd + k2*v_ef
            i_cd = k3*v_ab + k4*v_cd + k5*v_ef
            i_ef = k6*v_ef + k7
        - Estampa envolve apenas matrizes (Gn, In).

    Componente (b):
        - Equações:
            i_ab = k1*v_ab + k2*v_cd + k3*i_ef
            i_cd = k4*v_ab + k5*i_ef + k6
            v_ef = k7*v_ab + k8*v_cd
        - Neste caso, a corrente i_ef e a tensão v_ef 
          precisam ser tratadas como variáveis extras na 
          formulação MNA (introdução de variáveis auxiliares).

======================================================================
"""
# Questão 3

# letra a

def umComponenteArbDC(noA, noB, noC, noD, noE, noF, K1, K2, K3, K4, K5, K6, K7, Gn, In):

  Gn[noA,noC] += K1
  Gn[noA,noD] -= K1
  Gn[noB,noC] -= K1
  Gn[noB,noD] += K1

  Gn[noA,noE] += K2
  Gn[noA,noF] -= K2
  Gn[noB,noE] -= K2
  Gn[noB,noF] += K2

  Gn[noC,noA] += K3
  Gn[noC,noB] -= K3
  Gn[noD,noA] -= K3
  Gn[noD,noB] += K3

  Gn[noC,noC] += K4
  Gn[noC,noD] -= K4
  Gn[noD,noC] -= K4
  Gn[noD,noD] += K4

  Gn[noC,noE] += K5
  Gn[noC,noF] -= K5
  Gn[noD,noE] -= K5
  Gn[noD,noF] += K5

  Gn[noE,noE] += K6
  Gn[noE,noF] -= K6
  Gn[noF,noE] -= K6
  Gn[noF,noF] += K6

  In[noE] -= K7
  In[noF] += K7

  return Gn, In

# letra b

def doisComponenteArbDC(noA, noB, noC, noD, noE, noF, Ief, K1, K2, K3, K4, K5, K6, K7, K8, Gn, In):

  Gn[noA,noA] += K1
  Gn[noA,noB] -= K1
  Gn[noA,noC] += K2
  Gn[noA,noD] -= K2
  Gn[noA, Ief] += K3

  Gn[noB,noA] -= K1
  Gn[noB,noB] += K1
  Gn[noB,noC] -= K2
  Gn[noB,noD] += K2
  Gn[noB, Ief] -= K3

  Gn[noC,noA] += K4
  Gn[noC,noB] -= K4
  Gn[noC, Ief]+= K5

  Gn[noD,noA] -= K4
  Gn[noD,noB] += K4
  Gn[noD, Ief] -= K5

  Gn[noE,Ief] += 1
  Gn[noF,Ief] -= 1

  Gn[Ief, noA] += K7
  Gn[Ief, noB] -= K7
  Gn[Ief, noC] += K8
  Gn[Ief, noD] -= K8
  Gn[Ief, noE] -= 1
  Gn[Ief, noF] += 1

  In[noC] -= K6
  In[noD] += K6

  return Gn, In
