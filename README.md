SISTEMA BANCARIO COM PYTHON

Objetivo: criar um sistema bancario com três implementações ( depositar, saque, extrato )

No DEPOSITO é necessario que o cliente informe o valor a ser depositado, o valor necessita ser positivo e que fique armazenado! 

No SAQUE o cliente precisa informar o valor a ser sacado! esse valor não pode ser maior que o saldo na conta, ele pode sacar até R$500,00 
por SAQUE, e só poderá sacar 3 vezes! os valores dos saques precisam ficar armazenados!

No EXTRATO, o valor dos depositos e saques precisam ser mostrados na tela para o cliente!

Fiz algumas modificações que achei interessante dentro do sistema, uma delas foi informar para o cliente no EXTRATO a quantidade de SAQUES DISPONIVEIS,
já que pela regra do exercicio só é permitido SACAR 3 VEZES, então implementei mais um PRINT() na parte do EXTRATO, onde ele faz o calculo de quantos 
saques ainda tem disponivel.

Fiz também algumas modificações esteticas no menu, e criei uma função LINHA() onde ela adiciona uma "borda" delimitando as sessões do MENU INTERATIVO.
