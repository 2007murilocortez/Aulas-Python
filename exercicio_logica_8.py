"""
O Gemini disse
Bora para mais um! Como a ideia é consolidar bem essa lógica antes de avançar para os laços de repetição, preparei um desafio bem prático e que tem tudo a ver com o mundo do hardware.

🖥️ Desafio: O Orçamento do PC Gamer
Imagine que você está montando um script para te ajudar a decidir se o seu dinheiro é suficiente para comprar as peças do seu setup novo (como aquele Ryzen 5 5500 e a RX 6600) para rodar um CS2 liso.

O que o programa deve fazer:
Entradas: Peça para o usuário digitar três valores (todos float):

O seu orçamento total (quanto dinheiro você tem).

O preço do Processador.

O preço da Placa de Vídeo.

Cálculo Base: Some o valor das duas peças para descobrir o Total das Peças.

Lógica de Decisão (A Regra de Negócio):

Se o Total das Peças for menor ou igual ao seu orçamento:
Printe "Orçamento aprovado! Partiu CS2. Troco: R$ [valor do troco]".

Senão, se o Total das Peças passar do orçamento em até R$ 200,00 (ou seja, faltou pouco dinheiro):
Printe "Quase lá! Faltam apenas R$ [valor que falta] para fechar a compra."

Senão (Else): (Passou de 200 reais do orçamento).
Printe "Orçamento estourado! Melhor dar uma segurada ou buscar outras peças."
"""



orcamento = float(input("Digite o valor do dinheiro que você tem: "))
valor_2 = float(input("Digite o valor do processador que você quer: "))
valor_3 = float(input("Digite o valor da placa de video que você quer: "))

total_das_pecas = valor_2 + valor_3

if total_das_pecas <= orcamento:
    print(f'Orçamento aprovado! Partiu CS2. Troco: R$ {orcamento - total_das_pecas}')
elif (total_das_pecas - orcamento) <= 200:
    print(f'Quase lá! Faltam apenas R$ {total_das_pecas - orcamento} para fechar a compra.')
else:
    print('Orçamento estourado! Melhor dar uma segurada ou buscar outras peças.')
