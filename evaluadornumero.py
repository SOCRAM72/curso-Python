class EvaluadorNumero:
    def __init__(self, numero):
        self.numero = numero
    
    def evaluar(self):
        if self.numero == 10:
           return "El numero ingresado es 10"
        elif self.numero == 7:
            return "se ha ingresado un comodin"
        elif self.numero % 2 == 0:
            return "El numero ingresado es par"
        else:
            return "El numero ingresado es impar"
           
def main():
    try:
        entrada = int(input("Ingrese un número: "))
        evaluador = EvaluadorNumero(entrada)
        resultado = evaluador.evaluar()
        print(resultado)
    except ValueError:
        print("por favor, ingresa un número válido.")
            
if __name__ == "__main__":
    main()