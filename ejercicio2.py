def calcular_promedio(nota1, nota2, nota3,nota4): #Encabezado de mi funcion 
    suma = nota1 + nota2 + nota3 #Cuerpo
    promedio = suma / 4
    return promedio #Retorno

resultado = calcular_promedio(8.0,9.0,7.0,6.0)
print(f"Promedio: {resultado:.2f}")

def mostrar_bienvenida():
    print("=== Sistema de Calificaciones ===") #sin parametros

def calcular_iva(precio, tasa=0.16): #patametro con valor por defecto
    return precio * (1 + tasa)

mostrar_bienvenida()
total1 = calcular_iva(100)
print(f"Total con IVA por defectos: ${total1:.2f}") #Usando valor por defecto de tasa

total2 = calcular_iva(100, 0.08) #Especificando una tasa diferente
print(f"Total con IVA espacial: ${total2:.2f}")

#Tu turno: Escribe una función calcular_descuento(precio, porcentaje=10) 
#que calcule el precio final con descuento. Pruébala una vez sin 
#especificar el porcentaje y otra vez con un porcentaje distinto.

def calcular_descuento(precio, porcentaje=0.10):
    return precio * (1 - porcentaje)
total=calcular_descuento(100)
print(f"Total con descuento: ${total:.2f}")
