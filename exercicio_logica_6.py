"""
🏍️ Desafio: O Checkout da Loja de Moto
Você vai criar o sistema de pagamento de uma loja online. O programa deve calcular o valor final da compra com base na forma de pagamento.

O que o programa deve fazer:
Entrada: Peça o valor_total da compra (float).

Escolha: Peça para o usuário digitar a forma de pagamento:

1 para PIX

2 para Cartão de Crédito

3 para Boleto

Lógica de Desconto/Juros:

Se for PIX (1): Aplique 10% de desconto no valor total.

Se for Cartão (2): Pergunte em quantas parcelas.

Se for até 2x: Preço normal (sem juros).

Se for 3x ou mais: Aplique 5% de juros no valor total.

Se for Boleto (3): O valor permanece o mesmo, mas exiba uma mensagem: "Boleto gerado! Aguarde a compensação".

Saída: Mostre o valor final a ser pago.
"""




valor_total = float(input("Digite o valor final da compra: "))
print("Formas de pagamento: 1 - PIX | 2 - CARTAO | 3 - BOLETO")
opcao = int(input("Escolha a opção: "))


if opcao == 1:
    print(f'O valor da compra no pix ficou em um total de {valor_total - (valor_total * 0.10)}')

if opcao == 2:
    parcela = int(input("Em quantas parcelas vai fazer? "))
    if parcela > 2:
        print(f"O valor total no cartao parcelado em {parcela} é de {valor_total + (valor_total * 0.05)}")
    else:
        print(f"O valor total no cartao parcelado em {parcela} é de {valor_total} ")

if opcao == 3:
    print(f"O valor no total ficou de {valor_total}")
    print("Boleto gerado! Aguarde a compensação")

