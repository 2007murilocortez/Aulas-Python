"""
O que o programa deve fazer:
Entradas: Peça o valor investido (float) e o tempo em meses (int).

Regra de Rendimento (Lógica de Faixas):

Até 6 meses: Rendimento de 5% sobre o valor.

De 7 a 12 meses: Rendimento de 10% sobre o valor.

Acima de 12 meses: Rendimento de 15% sobre o valor.

Saída: Calcule o valor final (Valor Inicial + Rendimento) e mostre na tela.
    """

vi = float(input("Digite o seu valor investido: "))
tm = int(input("Digite o tempo em meses: "))

if tm <= 6:
    taxa = 0.05
elif tm <= 12:
    taxa = 0.10
else:
    taxa = 0.15
    
print(f"O valor final é de {vi + (vi * taxa)} ")
