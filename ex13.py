matriz = [
    [3,2,12],
    [7,4,1],
    [6,8,9]
]

pares = [numero for linha in matriz for numero in linha if numero % 2 == 0]

print(pares)

