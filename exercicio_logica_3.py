salario = float(input("Digite o seu salario: "))
parcela = float(input("Digite o valor da parcela: "))

if parcela <= (salario * 0.20):
    print("O seu emprestimo foi aprovado!")
elif parcela > (salario * 0.20) and parcela <= (salario * 0.30):
    print("O seu emprestimo está em uma Analise Critica")
else:
    print("Seu emprestimo foi recusado!")