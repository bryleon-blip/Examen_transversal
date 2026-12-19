print ("Examen Transversal")

#menu y leer opcion
def mostrar_menu():
    print ("======= Menú principal =======")
    print ("1. Unidades por categoria")
    print ("2. Busqueda de herramienta por rango de precio")
    print ("3. Actulizar precio de herramienta")
    print ("4. Agregar herramienta")
    print ("5. Eliminar herramienta")
    print ("6. Salir")

def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6: 
        try:
            opcion = int (input("Ingrese una opcion (1-6): "))
            if opcion < 1 or opcion > 6:
                print ("Error: Debe ingresar un numero entero o una opcion valida ")
        except ValueError:
            print ("Error: Debe ingresar un numero entero o una opcion valida")    
    return opcion


#funciones del programa 
def unidades_categoria(herramientas, bodega, categoria):
    categoria = categoria.lower().upper()
    total = 0 
    nombre = 0 
    agotados = 0 
    
    for cod in herramientas:
        if herramientas [cod] [1] == categoria:
            nombre += 1
            unidades_disponibles = bodega [cod] [1]
            total += unidades_disponibles
            if unidades_disponibles == 0:
                agotados +=1
    if nombre == 0: 
        print ('No hay unidades disponibles')  
    else:
        print (f"Unidades disponibles: {unidades_disponibles}")
        print (f"Unidades agostadas {agotados} de {nombre}")           

def busqueda_precio (herramientas, bodega, p_min, p_max):
    encontrados = []
    for codigo in bodega:
        precio = bodega [codigo] [0]
        unidades = bodega [codigo] [1]
        if precio >= p_min and precio <= p_max and unidades !=0:
            encontrados.append(f'{herramientas [codigo][1] -- herramientas[codigo] [0]}')

def buscar_codigo(herramientas, codigo):
    for cod in herramientas:
        if cod == codigo:
            return True
        else:
            return False
    
#def actulizar_precio (bodega, codigo, nuevo_precio):

def eliminar_herramienta (herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas [0]
        del bodega [0]
        return True
    else: 
        return False
#condicones de la tabla 
def validar_codigo (codigo):
    return codigo.strip != ""
def validar_nombre (nombre):
    return nombre.strip != ""
def validar_categoria (categoria):
    return categoria.strip != ""
def validar_subcategoria (subcategoria):
    return subcategoria.strip != ""
def validar_marca(marca):
    return marca.strip != ""
def es_electrica(electrica):
    r=electrica.lower()
    return r=='s' or r=='n'
def validar_precio(precio):
    try:
        pre= int (precio)
        return precio >= 0
    except ValueError:
        return False
def validar_unidades(unidades):
    try:
        un= int (unidades)
        return unidades >= 0
    except ValueError:
        return False
    

    

opcion = 0 
while opcion !=6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categria a consultar: ")
        unidades_categoria(categoria)
    elif opcion == 2:
        p_min = 0
        p_max = 0
        try:
            p_min = int (input("Ingrese precio minimo: "))
            p_max = int (input("Ingrese precio maximo: "))
            if p_min >= 0  and p_min <= p_max:
                print ("Seguimos con el programa")
                busqueda_precio (p_min, p_max)
                
            else:
                print ("El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")     

        except ValueError:
            print ("Debe ingresar valores enteros")    

        
    
    elif opcion == 3:
        print ("Estamos en la opcion 3") 
        
        
    elif opcion == 4:
        print ("Estamos en la opcion 4") 

        codigo = input ("Ingrese codigo de la herramienta: ")
        nombre = input ("Ingrese nombre: ")
        categoria = input ("Ingrese categoria: ")
        subcategoria = input ("Ingrese subcategoria: ")
        marca = input ("Ingrese marca: ")
        origen = input ("Ingrese pais de origen: ")
        electrica = input ("¿Es electrica? (s/n): ")
        precio = input ("Ingrese precio: ")
        unidades = input ("Ingrese unidades: ")

        if not validar_codigo (codigo):
            print ("Dato erroneo")
        elif not validar_nombre (nombre):
            print ("Dato erroneo") 
        elif not validar_categoria (categoria):
            print ("Dato erroneo") 
        elif not validar_subcategoria (subcategoria):
            print ("Dato erroneo")
        elif not validar_marca(marca):
            print ("Dato erroneo")
        elif not es_electrica(electrica):
            print ("Dato erroneo")   
        elif not validar_precio(precio):
            print ("Dato erroneo")                                          
        elif not validar_unidades(unidades):
            print ("Dato erroneo")
        else:
            es_electrica = electrica.lower() == 's'
            agregado = agregado.herramientas(codigo.upper(), int(precio), int(precio))   


    elif opcion == 5:
        print ("Estamos en la opcion 5") 
        codigo = int (input("Ingrese el codigo a eliminar: ")).upper()
        if eliminar_herramienta (herramientas, bodega, codigo):
            print ("Libro eliminado")
        else:
            print ("No existe")    
    elif opcion == 6:
        print ("Programa finalizado.")   

#diccionarios 
herramientas = {
    'H001' : ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002' : ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003' : ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004' : ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005' : ['Taladro Percutor', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006' : ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True],
}                                       

bodega = {
    'H001' : [89990, 8],
    'H002' : [12990, 15],
    'H003' : [149990, 3],
    'H004' : [199990, 0],
    'H005' : [34990, 6],
    'H006' : [79990, 4],



}