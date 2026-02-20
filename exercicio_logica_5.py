saldo_conta = float(input("Digite o seu saldo da conta em R$: "))
valor_compra = float(input("Digite o valor da compra em R$: "))

captcha = input("Quanto é 5 + 2? ")

if captcha != ('7'):
    print("Acesso bloqueado: Suspeita de Bot")
elif valor_compra > saldo_conta:
    print("Saldo insuficiente para comprar BTC")
else:
    print("Compra de bitcoin realizada com sucesso!")