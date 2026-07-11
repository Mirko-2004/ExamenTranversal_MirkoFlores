libros = {
    'L001': ['sombras del sur', 'A. rojas', 'novela', 2019,
    'andresPress', False],
    'L002': ['Python En Ruta', 'M. diaz', 'tecnologia', 2023,
    'CodeBooks', True],
    'L003': ['Mar y Viento', 'c. silva', 'poesia', 2017, 'Litoral',
    False],
    'L004': ['Historia Breve', 'J. perez', 'Historia', 2015,
    'Cronos', False],
    'L005': ['Mundos lejanos', 'L. torres', 'ciencia ficcion', 2021,
    'orion', True],
    'L006': ['Cocina simple', 'R. soto', 'cocina', 2018, 'Sabores',
    False]
}

prestamos = {
    'L001': [500, 4],
    'L002': [700, 0],
    'L003': [300, 10],
    'L004': [400, 2],
    'L005': [600, 1],
    'L006': [350, 6], 
}

def texto_valido(texto):
    return texto.strip() != ''
def entero_positivo(n):
    return n >=0
def entero_no_negativo(n):
    return n >= 0
def copias_genero(genero):
    total = 0
    genero = genero.lower()

    for codigo in libros:
        if libros[codigo][2].lower() == genero:
            total += prestamos[codigo][1]
    print(f"el total de copias disponible es: {total}")

def busqued_multa(multa_min, multa_max):
    encontrados = []

    for codigo in prestamos:
        multa = prestamos[codigo][0]
        copias = prestamos[codigo][1]

        if multa_min <= multa_max and copias != 0:
            titulo = libros[codigo][0]
            encontrados.append(f'{titulo}--{codigo}')
    encontrados.sort()
    if len(encontrados) == 0:
        print("no hay libros en este rango de multa.")
    else:
        print("los libros encontrados son: ", encontrados)

def buscar_codigo(codigo):
    codigo = codigo.upper()

    for c in libros:
        if c.upper() == codigo:
            return True
    return False

def actualizar_multa(codigo, nueva_multa):
    codigo = codigo.upper()

    if buscar_codigo(codigo):
        prestamos[codigo][0] = nueva_multa
        return True
    return False

def agregar_libro(codigo, titulo, autor, genero, anio,
                  editorial, es_novedad, precio_multa,
                  copias_disponibles):
    codigo = codigo.upper()

    if buscar_codigo(codigo):
        return False
    
    libros[codigo] = [titulo, autor, genero, anio,
                      editorial, es_novedad]
    
    prestamos[codigo] = [precio_multa, copias_disponibles]
    return True
def eliminar_libro(codigo):
    codigo = codigo.upper()

    if buscar_codigo(codigo):
        del libros[codigo]
        del prestamos[codigo]
        return True
    
    return False

while True:
    print("======MENU======")
    print("1.- copias por genero. ")
    print("2.- busqueda de libros por rango de multa. ")
    print("3.- actualizar multa de libro. ")
    print("4.- agregar libro. ")
    print("5.- eliminar libro. ")
    print("6.- salir. ")

    opcion = input("ingrese una opcion: ")

    if opcion == '1':
        genero = input("ingrese el genero a consultar: ")
        copias_genero(genero)
    
    elif opcion == '2':
        while True:
            try:
                multa_min = int(input("ingrese la multa minima: "))
                multa_max =int(input("ingrese la multa maxima: "))

                if multa_min >= 0 and multa_max >=0 and multa_min <= multa_max:
                    break
                else:
                    print("debe ingresar valores validos.")
            except:
                print("debe ingresar valores enteros.")
        busqued_multa(multa_min, multa_max)
    
    elif opcion == '3':
        while True:
            codigo = input("ingrese el codigo de libros: ")
            try:
                nueva_multa = int(input("ingrese nueva multa: "))
                if nueva_multa > 0:
                    break
                else:
                    print("la nueva multa debe ser mayor que cero.")
            except:
                print("debe ingresar un numero entero.")
        if actualizar_multa(codigo, nueva_multa):
            print("multa actualizada")
        else:
            print("el codigo no existe")
    
    elif opcion == '4':

        codigo = input("ingrese el codigo del libro: ").upper()
        titulo = input("ingrese titulo: ")
        autor = input("ingrese autor: ")
        genero = input("ingrese genero: ")

        try:
            anio = input("ingrese año de publicacion: ")
        except:
            anio = -1
        editoral = input("ingrese editorial: ")
        novedad = input("¿es novedad? (si/no): ").lower()
        es_novedad = novedad == 'si'

        try:
            precio_multa = int(input("ingrese el precio de la multa: "))
        except:
            precio_multa = -1
        
        try:
            copias = int(input("ingrese copias disponibles: "))
        except:
            copias = -1

        if not texto_valido(codigo):
            print("codigo invalido")
        elif buscar_codigo(codigo):
            print("el codigo ya existe")
        elif not texto_valido(titulo):
            print("titulo invalido")
        elif not texto_valido(autor):
            print("autor invalido")
        elif not texto_valido(genero):
            print("genero invalido")
        elif not entero_positivo(anio):
            print("año invalido")
        elif not texto_valido(editoral):
            print("editorial invalida")
        elif novedad not in ['si', 'no']:
            print("debe ingresar si o no")
        elif not entero_positivo(precio_multa):
            print("multa invalida")
        elif not entero_no_negativo(copias):
            print("copias invalidas")
        else:
            if agregar_libro(codigo, titulo, autor, genero, anio,
                             editoral, es_novedad,
                             precio_multa, copias):
                print("libro agregado")
    
    elif opcion == '5':
        codigo = input("ingrese el codigo del libro a eliminar: ")

        if eliminar_libro(codigo):
            print("libro eliminado")
        else:
            print("el codigo no existe")
    
    elif opcion == '6':
        print("programa finalizado")
        break
    else:
        print("opcion invalida")
