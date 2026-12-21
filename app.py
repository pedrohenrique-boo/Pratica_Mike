def calcular_media(n1, n2):
    return (n1 + n2) / 2


nome = input("Nome:")
n1 = float(input("Nota 1 : "))
n2 = float(input("Nota 2: "))
media = calcular_media(n1,n2)
print(f"{nome}: media {media: 1f}")