#Conjunto 

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

# uniao (juntar os dois conjuntos)
uniao = conjunto_a |conjunto_b
print(uniao)

# Interseccao (Juntas elementos comum). Sao elementos em comum
# & faz interseccao entre os dois conjuntos
inter = conjunto_a & conjunto_b
print(inter)

# Diferenca (elementos que estao no conjunto_a, mas n estao no conjunto_b)

difer = conjunto_a - conjunto_b
print(difer)

# Diferenca simetrica (elementos que estao em ambos, n sao exibidos)

difer_sim = conjunto_a ^ conjunto_b
print(difer_sim)