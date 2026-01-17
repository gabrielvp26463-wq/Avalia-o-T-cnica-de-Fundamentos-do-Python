def main():
     Palind = input('Isso é um palindromo...? ')
     e_palindromo(Palind)

def e_palindromo(Palind):
    
     Separa = list(Palind.lower())

     QT = len(Palind)
     QTT = len(Palind)

     QC = QT - 1 

     V=0
     J=0
     while -1<QC: #3, 2, 2.1.0
          if Separa[QC] == Separa[J]:
               V+=1
     
          J+=1
          QC-=1
             
     
     if V == QTT:
          print("True")
     else: print("False")

if __name__ == "__main__":
     main()






	 

