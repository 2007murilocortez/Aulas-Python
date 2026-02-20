"""

Como a sua base de if/elif/else já está sólida, o verdadeiro desafio na programação não é conhecer os comandos, mas sim saber combiná-los quando as regras de negócio entram em conflito.

Vamos construir um sistema de Radar de Navegação. A leitura correta de coordenadas e rotas é vital para evitar acidentes no mar.

⚓ Desafio: O Sistema Anticolisão do Navio
Você está programando o radar de um navio cargueiro. O sistema detecta a presença de outras embarcações e precisa emitir alertas baseados na distância e no setor (a direção) em que o outro navio está.

O que o programa deve fazer:
Entradas:

Peça a distancia do outro navio em km (float).

Peça o setor onde ele está (string). O usuário vai digitar: "Norte", "Sul", "Leste" ou "Oeste".

As Regras do Radar (Atenção aqui!):

Regra 1 (Crítica): Se a distância for menor que 2 milhas, NÃO IMPORTA o setor. O sistema deve gritar: "ALERTA VERMELHO: Risco de Colisão!"

Regra 2 (Rota Principal): Se a distância estiver entre 2 e 5 milhas (inclusive) E o navio estiver no setor "Norte" OU "Sul" (que é a frente e a traseira do seu navio): Exiba "Atenção: Tráfego na rota principal."

Regra 3 (Flancos): Se a distância estiver entre 2 e 5 milhas (inclusive) E o navio estiver no setor "Leste" OU "Oeste" (nas laterais): Exiba "Monitoramento normal. Navio no flanco."

Regra 4 (Seguro): Se a distância for maior que 5 milhas, independente do setor: Exiba "Área limpa."
"""


distancia_navio = float(input("Digite a distancia do outro navio em KM: "))
direcao_navio = str(input("Digite para qual direcao ele esta: ")).upper()



if distancia_navio < 2:
    print("ALERTA VERMELHO: Risco de Colisão!")
elif distancia_navio <= 5 and (direcao_navio == "NORTE" or direcao_navio == "SUL"):
    print("Atenção: Tráfego na rota principal.")
elif distancia_navio <= 5 and (direcao_navio == "LESTE" or direcao_navio == "OESTE"):
    print("Monitoramento normal. Navio no flanco.")
else:
    print('Area limpa')


