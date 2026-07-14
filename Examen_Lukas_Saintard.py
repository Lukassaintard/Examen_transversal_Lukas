def mostrar_menu():
    print("======= MENÚ PRINCIPAL =======")
    print("1. Copias por género")
    print("2. Buscar libros por rango de multa")
    print("3. Actualizar multa")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("==============================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Opción no válida")

        except ValueError:
            print("Debe ingresar un número")


def copias_genero(genero, libros, prestamos):
    total = 0

    for codigo in libros:
        if libros[codigo][2].lower() == genero.lower():
            total = total + prestamos[codigo][1]

    print("Cantidad de copias disponibles:", total)


def busqueda_multa(multa_min, multa_max, libros, prestamos):
    lista_libros = []

    for codigo in prestamos:
        multa = prestamos[codigo][0]
        copias = prestamos[codigo][1]

        if multa >= multa_min and multa <= multa_max:
            if copias > 0:
                titulo = libros[codigo][0]
                lista_libros.append(titulo + " - " + codigo)

    lista_libros.sort()

    if len(lista_libros) == 0:
        print("No hay libros en ese rango")
    else:
        print("Libros encontrados:")

        for libro in lista_libros:
            print(libro)


def buscar_codigo(codigo, prestamos):
    if codigo in prestamos:
        return True
    else:
        return False


def actualizar_multa(codigo, nueva_multa, prestamos):
    if buscar_codigo(codigo, prestamos):
        prestamos[codigo][0] = nueva_multa
        return True
    else:
        return False


def agregar_libro(codigo, titulo, autor, genero, año, editorial,
                  novedad, multa, copias, libros, prestamos):

    if buscar_codigo(codigo, prestamos):
        return False

    libros[codigo] = [
        titulo,
        autor,
        genero,
        año,
        editorial,
        novedad
    ]

    prestamos[codigo] = [
        multa,
        copias
    ]

    return True


def eliminar_libro(codigo, libros, prestamos):
    if buscar_codigo(codigo, prestamos):
        del libros[codigo]
        del prestamos[codigo]
        return True
    else:
        return False


libros = {}
prestamos = {}

opcion = 0

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        genero = input("Ingrese el género: ")

        if genero != "":
            copias_genero(genero, libros, prestamos)
        else:
            print("El género no puede estar vacío")

    elif opcion == 2:
        try:
            multa_min = int(input("Ingrese la multa mínima: "))
            multa_max = int(input("Ingrese la multa máxima: "))

            if multa_min >= 0 and multa_max >= multa_min:
                busqueda_multa(
                    multa_min,
                    multa_max,
                    libros,
                    prestamos
                )
            else:
                print("Rango de multas incorrecto")

        except ValueError:
            print("Las multas deben ser números enteros")

    elif opcion == 3:
        seguir = "s"

        while seguir.lower() == "s":
            codigo = input("Ingrese el código del libro: ").upper()

            try:
                nueva_multa = int(input("Ingrese la nueva multa: "))

                if nueva_multa > 0:
                    resultado = actualizar_multa(
                        codigo,
                        nueva_multa,
                        prestamos
                    )
                    if resultado:
                        print("Multa actualizada correctamente")
                    else:
                        print("El código no existe")
                else:
                    print("La multa debe ser mayor que cero")

            except ValueError:
                print("Debe ingresar un número entero")

            seguir = input("¿Desea actualizar otra multa? (s/n): ")

    elif opcion == 4:
        codigo = input("Ingrese el código: ").upper()
        titulo = input("Ingrese el título: ")
        autor = input("Ingrese el autor: ")
        genero = input("Ingrese el género: ")
        editorial = input("Ingrese la editorial: ")
        respuesta_novedad = input("¿Es novedad? (s/n): ")

        datos_correctos = True

        if codigo == "":
            print("El código no puede estar vacio")
            datos_correctos = False
        if titulo == "":
            print("El título no puede estar vacio")
            datos_correctos = False
        if autor == "":
            print("El autor no puede estar vacio")
            datos_correctos = False
        if genero == "":
            print("El género no puede estar vacio")
            datos_correctos = False
        if editorial == "":
            print("La editorial no puede estar vacia")
            datos_correctos = False
        if respuesta_novedad.lower() != "s" and respuesta_novedad.lower() != "n":
            print("Debe ingresar s o n")
            datos_correctos = False

        try:
            año = int(input("Ingrese el año: "))
            multa = int(input("Ingrese el precio de la multa: "))
            copias = int(input("Ingrese las copias disponibles: "))

            if año <= 0:
                print("El año debe ser mayor que cero")
                datos_correctos = False

            if multa <= 0:
                print("La multa debe ser mayor que cero")
                datos_correctos = False

            if copias < 0:
                print("Las copias no pueden ser negativas")
                datos_correctos = False

        except ValueError:
            print("Año, multa y copias deben ser números enteros")
            datos_correctos = False

        if respuesta_novedad.lower() == "s":
            novedad = True
        else:
            novedad = False

        if datos_correctos:
            resultado = agregar_libro(
                codigo,
                titulo,
                autor,
                genero,
                año,
                editorial,
                novedad,
                multa,
                copias,
                libros,
                prestamos
            )

            if resultado:
                print("Libro agregado correctamente")
            else:
                print("El codigo ya se encuentra registrado")

    elif opcion == 5:
        codigo = input("Ingrese el codigo del libro: ").upper()

        resultado = eliminar_libro(
            codigo,
            libros,
            prestamos
        )

        if resultado:
            print("Libro eliminado correctamente")
        else:
            print("El ccodigo no existe")

    elif opcion == 6:
        print("Programa finalizado")