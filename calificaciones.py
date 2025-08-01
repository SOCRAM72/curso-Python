def pedir_calificaciones():
    calificaciones = []
    cantidad = int(input("¿cuantas calificaciones desea ingresar? "))
    for i in range(cantidad):
        nota = float(input(f"ingrese la calificación del estudiante #{i + 1}: "))
        while nota < 0 or nota > 5:
            print(" calificación inválida. Deve estar entre 0 y 5.")
            nota = float(input(f"Reingrese la calificación del estudiante #(i + 1): "))
        calificaciones.append(nota)
    return calificaciones

def calcular_promedio(calificaciones):
    return sum(calificaciones) / len(calificaciones)

def mostrar_resultados(promedio):
    print(f"promedio final: {promedio:.2f}")
    if promedio >= 3.0:
        print("¡aprobaste!")
    else:
        print("No aprobaste. ¡sigue intentandolo")
        
def main():
    print("=== calculadorade promedios ===")
    calificaciones = pedir_calificaciones()
    promedio = calcular_promedio(calificaciones)
    mostrar_resultados(promedio)
    
if __name__ == "__main__":
    main()         