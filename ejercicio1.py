#¿Que es un subprograma?
#Un subprograma es un bloque de codigo independiente, con su propio nombre, que realiza
#una tarea especifica y puede ser invocado (llamado) desde cualquier parte del programa, las
#veces que necesite.

#Funciones y procedimientos.
#Funcion: subprograma que SIEMPRE regresa un valor al punto donde fue llamado, usando la 
#sentencia return. Se usa cuando necesitas un resultado para seguir trabajando con el.

#Procedimiento: subprograma que reliza una accion (mostrar algo, modificar datos, guardar 
#informacion), pero no necesariamente regresa un valor utilizable. Se usa cando el objetivo
#es ejecutar una tarea, no obtener un dato de vuelta.

#def
#public static int sumar(int a, int b){ return a + b}

#EJERCICIO 1: Funcion vs procedimiento

def calcular_area_rectangulo(base,altura):
    area = base * altura
    return area # <- regresa un valor: es FUNCION

def mostrar_resultado(nombre, area):
    print(f"El area de {nombre} es {area} m2") # <- no regresa nada: es PROCEDIMIENTO

#uso de ambos subprogramas
resultado = calcular_area_rectangulo(5, 5)
mostrar_resultado("el terreno", resultado)

#Tu turno: Escribe un procedimiento llamado saludar(nombre) 
#que imprima un saludo personalizado, y una función llamada 
#es_mayor_de_edad(edad) que regrese True o False. Usa ambos en un mini programa.

#Ejercicio2: El error de no usar return

def calcular_doble(numero):
    doble = numero * 2
    print(doble)

resultado = calcular_doble(10)
print(resultado)  

#Tu turno: Corrige el Ejercicio 2 para que calcular_doble regrese el valor 
# correctamente con return, y que sea el print(resultado) el que se encargue de mostrarlo.

def calcular_doble(numero):
    doble = numero * 2
    return doble

resultado = calcular_doble(10)
print(resultado)