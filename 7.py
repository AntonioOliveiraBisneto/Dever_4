def mdc(a,b):
    if b==0:
        return a
    return mdc(b,a%b)

resultados=mdc(25,60)
print(resultados)