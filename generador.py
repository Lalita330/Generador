import random

Contraseña_para_usuario = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

longitud = int(input("Introduce la longitud de la contraseña: "))

contra_generada = ""

for i in range(longitud):
    contra_generada += random.choice(Contraseña_para_usuario)

print("Contraseña Generada:", contra_generada)
