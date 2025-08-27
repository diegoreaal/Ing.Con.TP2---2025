# Ejercicios del 2.1 al 2.21

# 2.1
print("2.1: Mi Primer Código En Python.")

# 2.2
print("2.2:\nA B C\nD E F\nG H I")

# 2.3
respuesta = input("2.3: ¿Qué estás estudiando? ")
print("2.3: Estás estudiando:", respuesta)

# 2.4
pais = input("2.4: ¿En qué país vives? ")
print("2.4: Vives en:", pais)

# 2.5
nombre = "David Bowman"
edad = 51
print("2.5: Nombre =", nombre, ", Edad =", edad)

# 2.6
nombre = "Julia"
apellido = "Roberts"
nombrecompleto = nombre + " " + apellido
print("2.6:", nombrecompleto)

# 2.7
materia = "Ingeniería del conocimiento"
print("2.7: Estás estudiando " + materia)

# 2.8
num1 = "35"
num1 = int(num1)
print("2.8:", type(num1))

# 2.9
nombre_asociado = "Ana"
numero_asociado = 12345
print(f"2.9: Estimado/a {nombre_asociado}, su número de asociado es: {numero_asociado}")

# 2.10
print("2.10:", 874 // 27)

# 2.11
print("2.11:", round(10.676767))

# 2.12
def producto_mas_caro(productos):
    return max(productos, key=lambda x: x[1])

productos = [("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30)]
print("2.12:", producto_mas_caro(productos))

# 2.13
def promedio_estudiante(estudiantes, matricula):
    calificaciones = estudiantes[matricula]["calificaciones"]
    return sum(calificaciones.values()) / len(calificaciones)

estudiantes = {
    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}
}
print("2.13:", promedio_estudiante(estudiantes, 101))

# 2.14
def analizar_temperaturas(temperaturas):
    return sum(temperaturas)/len(temperaturas), max(temperaturas), min(temperaturas)

temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]
print("2.14:", analizar_temperaturas(temperaturas))

# 2.15
def calcular_promedio(*args):
    return sum(args)/len(args)

print("2.15:", calcular_promedio(85, 90, 78, 92))

# 2.16
def crear_perfil(**kwargs):
    return kwargs

print("2.16:", crear_perfil(nombre="Luis", edad=25, email="juan@mail.com", ciudad="Mendoza"))

# 2.17
def empleados_con_salario(empleados, salario_min):
    return {k:v for k,v in empleados.items() if v[2] > salario_min}

empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}
print("2.17:", empleados_con_salario(empleados, 3000))

# 2.18
def procesar_ventas(ventas):
    return sum(ventas), sum(ventas)/len(ventas)

ventas_diarias = [200, 450, 300, 400, 350, 500, 600]
print("2.18:", procesar_ventas(ventas_diarias))

# 2.19
def analizar_resultados(resultados):
    goles_a = sum([v[0] for v in resultados.values()])
    goles_r = sum([v[1] for v in resultados.values()])
    return goles_a, goles_r

resultados = {"Equipo A": (3, 2), "Equipo B": (1, 1), "Equipo C": (4, 0)}
print("2.19:", analizar_resultados(resultados))

# 2.20
def configurar_app(**kwargs):
    return kwargs

print("2.20:", configurar_app(modo_oscuro=True, idioma="es", notificaciones=False))

# 2.21
def ordenar_puntuaciones(puntuaciones):
    return sorted(puntuaciones, key=lambda x: x[1], reverse=True)

puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]
print("2.21:", ordenar_puntuaciones(puntuaciones))

# 2.22
paquetes = [("Paris", 200, 5), ("Roma", 150, 4), ("Londres", 180, 3)]
def calcular_precios(paquetes):
    return {destino: precio * dias for destino, precio, dias in paquetes}

print("2.22:", calcular_precios(paquetes))

# 2.23
inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]
def actualizar_inventario(inventario, ventas):
    return [inv - v for inv, v in zip(inventario, ventas)]

print("2.23:", actualizar_inventario(inventario, ventas))

# 2.24
def organizar_eventos(*args):
    for i, evento in enumerate(args, start=1):
        print(f"2.24: {i}. {evento}")

organizar_eventos("Concierto", "Exposición de arte", "Conferencia")

# 2.25
def analizar_finanzas(**kwargs):
    return sum(kwargs.values())

print("2.25:", analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500))

# 2.26
def registro_empleado(nombre, edad, salario, **kwargs):
    datos = {"nombre": nombre, "edad": edad, "salario": salario}
    datos.update(kwargs)
    return datos

print("2.26:", registro_empleado("Ana", 30, 3000, direccion="Calle Falsa 123", telefono="123456789"))

# 2.27
ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]
def estadisticas_ventas(ventas):
    return {"total": sum(ventas), "promedio": sum(ventas)/len(ventas), "max_ventas": max(ventas)}

print("2.27:", estadisticas_ventas(ventas_mensuales))

# 2.28
biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}
def libros_recientes(biblioteca):
    return [titulo for titulo, datos in biblioteca.items() if datos["año"] > 2000]

print("2.28:", libros_recientes(biblioteca))

# 2.29
notas_estudiantes = [("Ana", [85, 90, 78]), ("Luis", [88, 92, 80]), ("María", [75, 85, 70])]
def promedio_notas(notas):
    return {nombre: sum(calificaciones)/len(calificaciones) for nombre, calificaciones in notas}

print("2.29:", promedio_notas(notas_estudiantes))

# 2.30
def configurar_perfiles(usuarios, **kwargs):
    return {usuario: list(kwargs.values()) for usuario in usuarios}

usuarios = ["Ana", "Luis", "María"]
print("2.30:", configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False))

# 2.31
def publicar(usuario, texto, etiquetas=[], **kwargs):
    publicacion = {"usuario": usuario, "texto": texto, "etiquetas": etiquetas}
    publicacion.update(kwargs)
    return publicacion

print("2.31:", publicar("Juan", "Mi primer post!", etiquetas=["#hola", "#primerPost"], visibilidad="publica", likes=100))

# 2.32
def simular_ventas(*ventas):
    return sum(cantidad * precio for _, cantidad, precio in ventas)

print("2.32:", simular_ventas(("Producto A", 10, 15.0), ("Producto B", 5, 25.0), ("Producto C", 3, 50.0)))

# 2.33
reservas = {"2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)], "2024-08-16": [("Luis", 101, 150)]}
def hacer_reserva(reservas, fecha, nombre, habitacion, precio):
    if any(h == habitacion for _, h, _ in reservas.get(fecha, [])):
        return "Habitación no disponible"
    reservas.setdefault(fecha, []).append((nombre, habitacion, precio))
    return reservas

print("2.33:", hacer_reserva(reservas, "2024-08-15", "Pedro", 103, 200))

# 2.34
encuestas = {"¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4], "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]}
def analizar_encuestas(encuestas):
    return {pregunta: {resp: respuestas.count(resp) for resp in set(respuestas)} for pregunta, respuestas in encuestas.items()}

print("2.34:", analizar_encuestas(encuestas))

# 2.35
rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona", "Valencia", 350)]
distancias_max = [600, 400, 500]
def rutas_validas(rutas, max_dist):
    return [ruta for ruta, limite in zip(rutas, max_dist) if ruta[2] <= limite]

print("2.35:", rutas_validas(rutas, distancias_max))

# 2.36
inventario_tiendas = {"Tienda A": {"producto_1": 50, "producto_2": 30}, "Tienda B": {"producto_1": 20, "producto_2": 40}}
def actualizar_inventario_tienda(tienda, **kwargs):
    for prod, cambio in kwargs.items():
        inventario_tiendas[tienda][prod] += cambio
    return inventario_tiendas

print("2.36:", actualizar_inventario_tienda("Tienda A", producto_1=10, producto_2=-5))

# 2.37
hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]
def filtrar_hashtags(hashtags, tendencias, umbral=100):
    return [tag for tag, freq in tendencias if freq > umbral]

print("2.37:", filtrar_hashtags(hashtags, tendencias))

# 2.38
suscripciones = {"Jose": ["mensual", "anual"], "Ana": ["mensual"]}
def actualizar_suscripcion(usuario, suscripcion, **kwargs):
    suscripciones.setdefault(usuario, []).append(suscripcion)
    return {"usuario": usuario, "suscripciones": suscripciones[usuario], **kwargs}

print("2.38:", actualizar_suscripcion("Luis", "mensual", auto_renovacion=True))

# 2.39
precios_diarios = [100, 105, 102, 110, 108]
operaciones = [("compra", 0), ("venta", 3), ("compra", 2), ("venta", 4)]
def calcular_beneficio(precios, operaciones):
    beneficio, comprado = 0, 0
    for accion, dia in operaciones:
        if accion == "compra":
            comprado = precios[dia]
        else:
            beneficio += precios[dia] - comprado
    return beneficio

print("2.39:", calcular_beneficio(precios_diarios, operaciones))

# 2.40
estudiantes = {101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]}, 102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]}, 103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}}
def ranking_estudiantes(estudiantes):
    promedios = {}
    for id_est, materias in estudiantes.items():
        total = sum(sum(notas) for notas in materias.values())
        cantidad = sum(len(notas) for notas in materias.values())
        promedios[id_est] = total / cantidad
    return sorted(promedios.items(), key=lambda x: x[1], reverse=True)

print("2.40:", ranking_estudiantes(estudiantes))
