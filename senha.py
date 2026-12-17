import random

# Todos os caracteres que a senha pode ter
characters = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

# Comprimento da senha, informado pelo usuário
length = int(input("Qual o comprimento da senha? "))

# Variável que vai guardar a senha gerada
password = ""

# Loop que escolhe um caractere aleatório a cada volta
for i in range(length):
    password += random.choice(characters)

print("Senha gerada:", passwo
