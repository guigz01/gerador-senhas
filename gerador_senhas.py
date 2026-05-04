import random
import string

# Define os caracteres disponíveis
letras = string.ascii_letters   # a-z e A-Z
numeros = string.digits         # 0-9
simbolos = "!@#$%&*"           # símbolos mais comuns

print("===== GERADOR DE SENHAS =====\n")

# Pergunta as preferências
tamanho = int(input("Quantos caracteres você quer que a sua senha tenha: "))
usar_numeros  = input("Incluir números? (s/n): ").lower() == "s"
usar_simbolos = input("Incluir símbolos? (s/n): ").lower() == "s"

# Monta o conjunto de caracteres com base nas escolhas
caracteres = letras
if usar_numeros:
    caracteres += numeros
if usar_simbolos:
    caracteres += simbolos

# Gera a senha escolhendo caracteres aleatórios
senha = "".join(random.choice(caracteres) for _ in range(tamanho))

print(f"\nSua senha: {senha}")
print("\n=============================")