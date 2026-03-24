def maior_n(lista):
    if len(lista)==1:
        return lista[0]
    maior_resto=maior_n(lista[1:])
    if lista[0]>maior_resto:
        return lista[0]
    return maior_resto

resultado=maior_n((3,7,13,9,34,8,2,1,7,5))
print(resultado)