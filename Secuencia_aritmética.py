#Secuencia aritmética
inicio=int(input("Primer número:"))
diferencia=int(input("Diferencia:"))
limite=int(input("Limite maximo:"))
num=inicio
while True:
    print(num,end="")
    num+=diferencia
    if num>limite:
        break
    print("\nSecuencia aritmetica desde",inicio,"hasta",limite)
    