import random 

elementos = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

longitud = int(input('Ingrese longitud de su contraseña'))

password = ''

for i in range(longitud):
    password += random.choice(elementos)

print(password)
