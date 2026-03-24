def palindromo(texto):
    if len(texto)<=1:
        return True
    elif texto[0]!=texto[-1]:
        return False
    return palindromo(texto[1:-1])

resultado=palindromo("socorrammesubinoonibusemmarrocos")
print(resultado)