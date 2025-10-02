# Circuitos Elétricos 2 ⚡

Este repositório reúne implementações em **Python** para análise de circuitos elétricos, desenvolvidas na disciplina **Circuitos Elétricos 2**.  
O foco está na **Análise Nodal Modificada (MNA)** e no uso de **estampas de componentes** para modelar resistores, fontes independentes e fontes controladas.

## 📚 Conteúdo

### Estampas de componentes básicos
- Resistores  
- Fontes de corrente e tensão (independentes)  
- Fontes controladas (CCCS, VCCS, CCVS, VCVS)  

### Estampas de componentes arbitrários
- Definição e implementação de novos elementos com múltiplos terminais  

### Resolução de netlists
- Construção manual da matriz de admitâncias (`Gn`) e vetor de correntes (`In`)  
- Resolução de sistemas lineares com `numpy.linalg.solve`  
- Exemplos práticos baseados em netlists fornecidas em aula  
