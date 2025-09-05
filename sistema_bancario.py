def linha():
    print("=" *40)


menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    print("\n============== MENU ================")
    opcao = input(menu)
    linha()



    
    if opcao == "d":
        print("\n============== DEPOSITAR ================")
        valor = float(input("informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
        
        else:
            print("operação falhou! O valor informado é invalido.")
        linha()




    elif opcao == "s":
        print("\n============== SAQUE RÁPIDO ================")
        valor = float(input("Informe o valor do saque: "))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES


        if excedeu_saldo:
            print("Operação falhou! Você não tem saldo suficiente.")

        elif excedeu_limite:
            print("Operação falhou! O valor do saque excede o limite.")

        elif excedeu_saques:
            print("Operação falhou! Número máximo de saques excedidos.")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R$ {valor:.2f}\n"
            numero_saques += 1
        else:
            print("Operação falhou! O valor informmado é invalido.")




    elif opcao == "e":
        print("\n============== EXTRATO ================")
        print("Não foram realizadas movimentações" if not extrato else extrato)
        print(f"\n Saldo: R${saldo:.2f}")
        print(f"\n limite de saques disponiveis: {LIMITE_SAQUES - numero_saques}")
        linha()
    elif opcao == "q":
        break

    
    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")