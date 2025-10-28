
usuario = "Lina28"
contraseña = 217812
personal = {
    "nombre" : "Lina",
    "edad" : 28,
    "color" : "violeta",
    "ciudad" : "Medellín",
    "telefono" : 3897845612,
    "profesion" : "Chef"
}

menu = ["mostrar", "agregar", "eliminar", "conversacion", "salir"]

saludos = ["Hola, ¿Cómo estás?", "Buenas, ¿Qué me cuentas?", "Hola, ¿Qué tal?", "Ey que más", "Hola, ¿Cómo vas?", "¿Qué onda?"]

print("Hola, soy tu asistente")

intentos = 0
acceso = False 

while intentos < 3:
    perfil = input("Ingresa tu ususario: ")
    clave = int(input("Ingresa tu contraseña: "))
    if (perfil == usuario and contraseña == clave):
        print("¿Que deseas hacer hoy?")
        acceso = True
        intentos = 3
    else:
        print("La información es incorrecta")
        intentos += 1
    
seleccion = ""
mensaje = ""
import random

if acceso == True:
    while seleccion != "salir":
        print(menu)
        seleccion = input("Escribe que quieres hacer con tus datos: ")
        if (seleccion == "mostrar"):
            print(personal)
        elif (seleccion == "agregar"):
            nombre_dato = input("Ingresa el nombre del nuevo tipo de dato: ")
            dato = input("Ingrese el valor del dato: ")
            personal[nombre_dato] = dato
            print(personal)
        elif (seleccion == "eliminar"):
            elimnar = input("Ingrese el dato que desea eliminar: ")
            valor_eliminado = personal.pop(elimnar)
            print(personal)
        elif (seleccion == "conversacion"):
            saludar = input("saluda :")
            elemento_aleatorio = random.choice(saludos)
            print(elemento_aleatorio)
            while mensaje != "terminar":
                print("Si quieres terminar la conversacion escribe terminar")
                mensaje = input("pregunta un dato tuyo :")
                if mensaje == "nombre":
                    print("Tu nombre es:", personal["nombre"])
                elif mensaje == "edad":
                    print("Tu edad es: ", personal["edad"])
                elif mensaje == "color":
                    print("Tu color es: ", personal["color"])
                elif mensaje == "ciudad":
                    print("Tu ciudad es: ", personal["ciudad"])
                elif mensaje == "telefono":
                    print("Tu telefono es: ", personal["telefono"])
                elif mensaje == "profesion":
                    print("Tu profesion es: ", personal["profesion"])
                elif mensaje == "terminar":
                    print("Hasta luego, vuelve pronto")
                    break
                else:
                    print("No tengo información sobre eso aún")
        elif (seleccion == "salir"):
            print ("Vuelve pronto")
            break
        else:
            print("Ingresa el nombre correctamente")
