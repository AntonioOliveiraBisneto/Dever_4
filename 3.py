def inverte_texto(texto):
    if texto == "":
        return ""
    return texto[-1]+inverte_texto(texto[:-1])

resultado=inverte_texto("socorram me subi no onibus em marrocos")
print(resultado)