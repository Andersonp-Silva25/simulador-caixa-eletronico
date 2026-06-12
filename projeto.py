# Simulando um Caixa Eletronico

# O usuario tem um saldo inicial de R$ 500 e pode
# sacar dinheiro até zerar o saldo ou encerrar

saldo_usuario = 500

while saldo_usuario > 0:
    saque = float(input("Informe o valor do saque (Ou digite zero para sair do sistema): "))

    if saque == 0:
        break;

    if saque > saldo_usuario:
        print("Saldo insuficiente! Saque nao efetuado")
    else:
        saldo_usuario -= saque
        print(f"Saque efetuado com sucesso! Seu novo saldo é {saldo_usuario:.2f}")

 print("Operacao finalizada")