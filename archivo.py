print("1.crear archivo")
print("2.guardar archivo")
print("3.leer archivo")
print("4.actualizar archivo")
print("5.salir")

opcion = int(input("ingrese una opcion: "))

if opcion == 1:
    
    f = open("archivo.txt", "w")
    f.write("nombre,matricula,correo,telefono\n")
    f.close()

elif opcion == 2:
    f = open("archivo.txt", "a")
    nombre = input("ingrese su nombre: ")
    matricula = input("ingrese su matricula: ")
    correo = input("ingrese su correo: ")
    telefono = input("ingrese su telefono: ")
    f.write(f"{nombre},{matricula},{correo},{telefono}\n")
    f.close()

elif opcion == 3:
    f = open("archivo.txt", "r")
    contenido = f.read()
    print(contenido)
    f.close()

elif opcion == 4:
    f = open("archivo.txt", "r")
    lineas = f.readlines()
    f.close()

    print("Contenido actual:")
    for linea in lineas:
        print(linea.strip())

    nombre = input("ingrese su nombre: ")
    matricula = input("ingrese su matricula: ")
    correo = input("ingrese su correo: ")
    telefono = input("ingrese su telefono: ")

    lineas.append(f"{nombre},{matricula},{correo},{telefono}\n")

    f = open("archivo.txt", "w")
    f.writelines(lineas)
    f.close()

elif opcion == 5:
    print("saliendo...")
    exit()
