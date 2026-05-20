# EX10
# Verifique se o número 3.0
# é int, float ou complex usando isinstance()
# e depois teste especificamente se é int
numero = 3.0

print("3.0 É float?", isinstance(numero, float))  
print("3.0 É int?", isinstance(numero, int))      
print("3.0 É complex?", isinstance(numero, complex))

if isinstance(numero, int):
    print("O número é um inteiro.")
else:
    print("O número NÃO é um inteiro.")