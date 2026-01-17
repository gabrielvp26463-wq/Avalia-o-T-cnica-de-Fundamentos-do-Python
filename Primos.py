import os

def main():
     N = int(input('Numeros primos até ')) #7
     ContarPrimo(N)

def ContarPrimo(N):
     #Um número primo é um número natural maior que 1 que não pode ser formado pela
     #multiplicação de dois números naturais menores
     MostrarPrimos = []     

     PrimosConhecidos = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97] 
     LPC = len(PrimosConhecidos)

     i=0
     while i<LPC: 

          if PrimosConhecidos[i] <= N:  
               MostrarPrimos.append(PrimosConhecidos[i])
               os.system('cls')
               print(MostrarPrimos)
          i+=1
          
    
if __name__ == "__main__":
     main()
