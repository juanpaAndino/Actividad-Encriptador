import random
def aplicar_cifrado(texto, llave):
    return "".join(chr(ord(c) ^ k) for c, k in zip(texto, llave))

texto = input("Texto: ")
llave = [random.randint(0, 1) for _ in texto]
cifrado = aplicar_cifrado(texto, llave)
descifrado = aplicar_cifrado(cifrado, llave)
print(f"Llave: {llave}\nCifrado: {repr(cifrado)}\nDescifrado: {descifrado}")