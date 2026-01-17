import os

def contar_vogais(VogaisS):
     QL = len(VogaisS)
     Separa = list(VogaisS)
     QV = 0

     i=0
     while i<QL:
          if Separa[i] == "a" or Separa[i] == "e" or Separa[i] == "i" or Separa[i] == "o" or Separa[i] == "u": QV+=1
          elif Separa[i] == "A" or Separa[i] == "E" or Separa[i] == "I" or Separa[i] == "O" or Separa[i] == "U": QV+=1
          os.system('cls')
          print("a palavra contem " + str(QV) + " vogais") #Resultado final
          i+=1
          

def main():
     VogaisS = input('Contador de vogal...? ')
     contar_vogais(VogaisS)
     
 
if __name__ == "__main__":
     main()