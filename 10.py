def primo(n,divisor=2):
    if n<=1:
        return False
    elif divisor*divisor>n:
        return True
    elif n%divisor==0:
        return False
    return primo(n,divisor+1)

resultado=primo(37)
print(resultado)