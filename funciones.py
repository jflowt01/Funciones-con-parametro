
#Funciones con un parametro
def mostrar_lenguaje(lenguaje: str):
    print(f"Estudiando a fondo: {lenguaje}")

mostrar_lenguaje("Python")

def estimar_calorias(minutos : int | float):
    calorias = minutos * 8.5
    print(f"En {minutos} minutos quemaste aproximadamente {calorias} kcal.")

estimar_calorias(45)

def convertir_dolares_pesos(dolares : int | float):
    pesos = dolares * 17.50
    print(f"${dolares} USD equivalen a ${pesos} MXN.")

convertir_dolares_pesos(100)


#Funciones con dos parametros
# Calcula el Índice de Masa Corporal (IMC)
def calcular_imc(peso_kg: float, altura_m: float):
    imc = peso_kg / (altura_m ** 2)
    print(f"Tu IMC es: {imc:.2f}")

calcular_imc(75, 1.78)


#Simula la conexión a una base de datos
def conectar_bd(usuario: str, puerto: int):
    print(f"Usuario '{usuario}' conectado a la base de datos por el puerto {puerto}.")

conectar_bd("_jair", 27017)


# Calcula el rendimiento de una inversión simple
def calcular_rendimiento(inversion_inicial: float, porcentaje_ganancia: float):
    total = inversion_inicial + (inversion_inicial * (porcentaje_ganancia / 100))
    print(f"Tu inversión creció a: ${total}")

calcular_rendimiento(5000, 10)

# Funciones con parametro y una variable 
# Muestra la rutina del día
def mostrar_rutina(grupo_muscular: str):
    print(f"La rutina de hoy se enfoca en: {grupo_muscular}")

# Definimos la variable
dia_hoy = "Espalda y Bíceps"
mostrar_rutina(dia_hoy)


# Ejecuta un comando simulado de terminal
def ejecutar_comando(comando: str):
    print(f"Ejecutando en terminal: root@kali:~# {comando}")

# Definimos la variable
comando_nmap = "nmap -sV 192.168.1.1"
ejecutar_comando(comando_nmap)


# Función 3: Verifica el estado de una API
def verificar_api(endpoint: str):
    print(f"Haciendo petición GET a la ruta: {endpoint} ... [200 OK]")

# Definimos la variable 
ruta_reservaciones = "/api/v1/reservaciones/chiapas"
verificar_api(ruta_reservaciones)


# Funciones de orden superior 


def doble(n: int | float):
    return n * 2

def cuadrado(n: int | float):
    return n ** 2

def formato_log(mensaje: str):
    return f"[LOG_SISTEMA]: {mensaje}"


def aplicar_a_diez(funcion_matematica):
    resultado = funcion_matematica(10)
    print(f"El resultado de aplicar la función al 10 es: {resultado}")

aplicar_a_diez(doble)



def escanear_puerto_base(funcion_procesamiento):
    puerto_objetivo = 8080
    resultado = funcion_procesamiento(puerto_objetivo)
    print(f"Escaneo finalizado. Resultado: {resultado}")

escanear_puerto_base(cuadrado)



def registrar_evento(funcion_formato):
    evento_generado = funcion_formato("Conexión a MongoDB exitosa")
    print(evento_generado)

registrar_evento(formato_log)