nivel = float(input("Digite a porcentagem do nivel da lixeira: "))

"""
if nivel <= 20:
    print("Lixeira Vazia")
elif nivel > 20 and nivel <= 70:
    print("Nivel moderado de lixo")
elif nivel > 70 and nivel < 90:
    print("Nível Crítico - Agendar Coleta")
elif nivel > 90 and nivel < 100:
    print("ALERTA: Lixeira Transbordando!")
else:
    print("Erro: Valor Inválido")
"""

if nivel <= 20:
    print("Vazia")
elif nivel <= 70: # Se chegou aqui, o Python já sabe que é maior que 20
    print("Moderado")
elif nivel <= 90: # Se chegou aqui, já sabe que é maior que 70
    print("Crítico")
elif nivel <= 100:
    print("Transbordando")
else:
    print("Valor Inválido")