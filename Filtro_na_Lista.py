numeros = [12, 5, 23, 8, 17, 40, 3, 30]

#filtrados = >15 e % 2 == 0
NL=len(numeros)

filtrados=[]
i=0

while i<NL:
     if numeros[i] > 15 and numeros[i] % 2 == 0:
          filtrados.append(numeros[i])
     i+=1
     
print(filtrados)