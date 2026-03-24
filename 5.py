def multiplicacao(a,b):
    if b==0:
        return 0
    return a +multiplicacao(a,b-1)

resultado=multiplicacao(7,7)
print(resultado)