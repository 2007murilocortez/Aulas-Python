"""
O cenário:
Você está desenvolvendo o software de um estacionamento. O valor da hora é R$ 10,00.

As regras:

Entrada: Peça a quantidade de horas que o veículo ficou estacionado (int).

Cálculo Base: O valor inicial é horas * 10.

Condições de Desconto/Taxa:

Se o veículo ficou mais de 5 horas: Aplique um desconto fixo de R$ 5,00 no total.

Se o veículo for uma Moto: Peça ao usuário para digitar S para Sim e N para Não. Se for Moto, dê 50% de desconto no valor final (após o desconto das horas, se houver).

Exemplo de saída esperada:

Se for um carro e ficar 6 horas: (6 * 10) - 5 = R$ 55,00.

Se for uma moto e ficar 6 horas: ((6 * 10) - 5) * 0.5 = R$ 27,50.
"""



valor_hora = 10
horas_estacionadas = int(input("Digite a quantiedade de horas estacionadas: "))
print('O veiculo é 1 - CARRO | 2 - MOTO')
opcao_veiculos = int(input("Escolha uma das opções: ")) 

if opcao_veiculos == 1:
    if horas_estacionadas > 5:
        print('Desconto de 5 R$ aplicado')
        print(f'O valor total em R$: {(horas_estacionadas * valor_hora) - 5}')

elif opcao_veiculos == 2:
    if horas_estacionadas > 5:
        print('Desconto de 50% + 5 R$ aplicado')
        print(f'O valor total em R$: {((horas_estacionadas * valor_hora) - 5) * 0.5}')

else:
    print('Veiculo invalido! Tente novamente')
