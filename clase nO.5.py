
class Numero:
    def __init__(self, numero):
        self.numero = numero

    def evaluarNumero(self):
        if self.numero & 1:
            print("impar")
            if self.numero == 7:
                print("\nel numero ingresado es un comodin")
        else:
            print("par")
            if self.numero == 10:
                print("\nEl numero ingresado es 10")
            
    def sumar(self,numeroASumar):
        return self.numero + numeroASumar


if __name__ == "__main__":
   
    numeroaevaluar = Numero (int(input("ingrese un numnero: \n")))
    numeroaevaluar.evaluarNumero()
    sumarealizada = numeroaevaluar.sumar(10)
    print("\nLa suma realizada es: ", sumarealizada)