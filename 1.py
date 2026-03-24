def soma_digitos(n):
    if n==0:
        return 0
    return (n%10)+soma_digitos(n//10)

resultado=soma_digitos(9264)
print(resultado)