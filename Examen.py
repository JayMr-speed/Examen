#rea un programa que solicite al n cantidad de personas. Para cada persona solicitar el nombre, su año de nacimiento y calcule su edad actual. Si la edad es mayor o igual a 18, muestra "Eres mayor de edad", de lo contrario muestra "Eres menor de edad".Guardar cada registro en una lista y luego mostrar los elementos de la lista uno a uno


from datetime import datetime


año_actual = datetime.now().year


personas = []


n = int(input("¿Cuántas personas deseas registrar? "))

for i in range(n):
    print(f"\nPersona {i+1}:")
    nombre = input("Ingrese el nombre: ")
    año_nacimiento = int(input("Ingrese el año de nacimiento: "))
    

    edad = año_actual - año_nacimiento

    if edad >= 18:
        estado = "Eres mayor de edad"
    else:
        estado = "Eres menor de edad"

    registro = {
        "nombre": nombre,
        "año_nacimiento": año_nacimiento,
        "edad": edad,
        "estado": estado
    }
    personas.append(registro)


print("\ Lista de personas registradas")
for persona in personas:
    print(f"Nombre: {persona['nombre']}, Año de nacimiento: {persona['año_nacimiento']}, "
          f"Edad: {persona['edad']}, Estado: {persona['estado']}")
