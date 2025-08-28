# Programa para verificar se um número é positivo, negativo ou zero

# Solicita um número do usuário
numero = float(input("Digite um número: "))

# Estrutura condicional
if numero > 0:
    print("O número é positivo.")
elif numero < 0:
    print("O número é negativo.")
else:
    print("O número é zero.")
