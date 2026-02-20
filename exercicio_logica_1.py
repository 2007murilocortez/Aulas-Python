"""
    O que fazer:
Crie um sistema de login simplificado que valide uma senha criada pelo usuário.

Entrada: Peça para o usuário criar uma senha.

Regras de Validação:

Se a senha tiver menos de 6 caracteres: Printe "Senha muito curta! (Mínimo 6)".

Se a senha for exatamente "123456" ou "admin123": Printe "Senha muito fraca e comum!".

Caso contrário (Else): Printe "Senha cadastrada com sucesso!".
    """

senha = input("Crie uma senha: ")

if len(senha) < 6:
    print("Senha muito curta! (Mínimo 6)")
elif senha == "123456" or senha == "admin123":
    print("Senha muito fraca e comum!")
else:
    print("Senha cadastrada com sucesso!")