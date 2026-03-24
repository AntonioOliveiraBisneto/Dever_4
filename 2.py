def contador_digitos(n):
    if n<10:
        return 1
    return 1 +contador_digitos(n//10)

resultado=contador_digitos(9264)
print(resultado)