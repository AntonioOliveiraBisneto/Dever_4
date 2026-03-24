def conta_repeticao(lista,n):
    if len(lista)==0:
        return 0
    elif lista[0]==n:
        return 1+conta_repeticao(lista[1:],n)
    return conta_repeticao(lista[1:],n)

print(conta_repeticao([1,2,3,2,4,2],2))