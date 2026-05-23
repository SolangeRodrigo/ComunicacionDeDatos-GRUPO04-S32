#Tabla de valores asociados a cada símbolo
tabla = {
    0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F', 6: 'G', 7: 'H', 8: 'I', 9: 'J',
    10: 'K', 11: 'L', 12: 'M', 13: 'N', 14: 'Ñ', 15: 'O', 16: 'P', 17: 'Q', 18: 'R',
    19: 'S', 20: 'T', 21: 'U', 22: 'V', 23: 'W', 24: 'X', 25: 'Y', 26: 'Z', 27: ' ',
    28: '!', 29: '@', 30: '#', 31: '$', 32: '%', 33: '*', 34: '(', 35: ')', 36: '-',
    37: '+', 38: '/', 39: '&', 40: ':', 41: ';', 42: ',', 43: '.', 44: '¿', 45: '?',
    46: '"', 47: "'", 48: '[', 49: ']', 50: '0', 51: '1', 52: '2', 53: '3', 54: '4',
    55: '5', 56: '6', 57: '7', 58: '8', 59: '9', 60: 'Á', 61: 'É', 62: 'Í', 63: 'Ó',
    64: 'Ú', 65: '°'
}

''' 

# Mi mensaje (va sin la comilla inicial ni final)
]")7Ó5S0"055V0Ó5.)"5Ó-.IM5O@I,)Á6I5Ó"5ÓÁ]@YO.)6I55
''' 
# ------------------------------ #

def ingresar_modulo():
    modulo = int(input("Ingrese el tamaño de la tabla (módulo): "))
    return modulo

'''
def ingresar_tabla(modulo):
    tabla = {}
    for i in range(modulo):
        # Ingresar símbolo por cada valor de 0 a modulo
        simbolo = input(f"Ingrese símbolo de valor {i}: ")
        
        # Si ingreso un enter como caracter, se toma como un espacio en blanco
        if simbolo == "":
            simbolo = " "
            
        tabla[i] = simbolo

    # Agrega lista de símbolos y valores de la tabla
    simbolos = [elemento for elemento in tabla.values()]
    valores = [valor for valor in tabla.keys()]

    print("\nSímbolos:\n", ", ".join(simbolos))
    print("\nValores:\n", ", ".join(map(str, valores)))
    
    return tabla
'''

#Ingreso de datos descubiertos (caracteres originales y sus encriptados)
def ingresar_datos_descubiertos():
    datos_descubiertos = {}
    cantidad_datos = int(input("Ingrese la cantidad de pares (tuplas) de datos descubiertos: "))
    
    for i in range(cantidad_datos):
        original = input(f"Ingrese el caracter original (par {i+1}): ")
        encriptado = input(f"Ingrese el caracter encriptado (par {i+1}): ")
        datos_descubiertos[original] = encriptado

    #Agrega lista de símbolos y valores de los datos descubiertos
    simbolos = [elemento for elemento in datos_descubiertos.values()]
    valores = [valor for valor in datos_descubiertos.keys()]

    print("\nCaracteres Originales:\n", ", ".join(valores))
    print("\nEncriptacion de caracteres originales:\n", ", ".join(map(str, simbolos)))
    
    return datos_descubiertos


#Cálculo de la semilla a partir del inverso multiplicativo
def calcular_semilla(inverso, modulo):

    #Teniendo el inverso correcto, se calcula la semilla
    #La semilla es el inverso del inverso (modular)
    for i in range(1, modulo):
        if (inverso * i) % modulo == 1:
            return i
    
    # Si no se encuentra un inverso, significa que no existe
    raise ValueError(f"No tiene semilla")


#Cálculo de inversos multiplicativos de todos los valores de la tabla
def inverso_multiplicativo_modular(tabla, modulo):
    inversos = {}  #Diccionario para almacenar los inversos
    
    for clave, caracter in tabla.items():
        #Busca valor del caracter en la tabla. Obtiene el valor asociado al caracter.
        valor_encriptado = clave
        
        for i in range(1, modulo):
            if (valor_encriptado * i) % modulo == 1:
                inversos[caracter] = i
                break 
    
    return inversos


#Ingreso de Mensaje encriptado
def ingresar_mensaje_encriptado():
    mensaje_encriptado = input("Ingrese mensaje encriptado (escribir tal cual el mensaje recibido):\n")
    return mensaje_encriptado


#Función para desencriptar caracter por caracter
def desencriptar(Y, a, b, modulo):
    
    X = (Y - b) * a
    X = X % modulo if X < 0 else X
    return X % modulo if X >= 0 and X < modulo else X


#Función para desencriptar mensaje
def desencriptar_mensaje(mensaje_encriptado, a, b, tabla, modulo):
    mensaje_desencriptado = ""
    for caracter in mensaje_encriptado:
        #Verifica primero que cada caracter del mensaje encriptado esté en la tabla
        if caracter in tabla.values():
            #Busca valor asociado al símbolo en la tabla
            #(valor, símbolo) son las tuplas de la tabla
            valor_encriptado = next(valor for (valor, simbolo) in tabla.items() if simbolo == caracter)
            
            #Desencripta usando la fórmula y la semilla
            valor_desencriptado = desencriptar(valor_encriptado, a, b, modulo)
            
            #Busca simbolo asociado al valor desencriptado de vuelta en la tabla
            mensaje_desencriptado += tabla[valor_desencriptado]
        else:
            mensaje_desencriptado += caracter
    
    return mensaje_desencriptado


#Función para verificar si algun inverso multiplicativo es el correcto para desencriptar
def verificar_inverso(inverso_multiplicativo, datos_descubiertos, b, tabla):
    for (original, encriptado) in datos_descubiertos.items():
        
        #Toma el valor del caracter encriptado
        Y_num = next(clave for (clave, valor) in tabla.items() if valor == encriptado)
        
        #Desencripta usando un inverso multiplicativo
        X = desencriptar(Y_num, inverso_multiplicativo, b, modulo)
        
        #Verifica si el inverso multiplicativo es el correcto
        #Si usando el inverso multiplicativo se obtiene el valor original, entonces es el correcto
        if tabla[X] != original:
            return False
    return True


#Función para mostrar mensaje desencriptado
def mostrar_mensaje_desencriptado(mensaje_encriptado, b):
    
    for inverso in inversos_multiplicativos.values():
        
        #Si encuentra el inverso correcta, devuelve true y desencripta mensaje
        if verificar_inverso(inverso, datos_descubiertos, b, tabla):
            
            print(f"\nEL INVERSO ES: {inverso} \n")
            
            print(f"\nLA SEMILLA ES (inverso del inverso): {calcular_semilla(inverso, modulo)} \n")
        
            mensaje_desencriptado = desencriptar_mensaje(mensaje_encriptado, inverso, b, tabla, modulo)
            
            print(f"\nMENSAJE DESENCRIPTADO:\n\n {mensaje_desencriptado} \n")
            break
    else:
        print("No se encontró una semilla correcta.")


# ------------------------------ #
#Entrada de datos

print("#### PyCode para Desencriptar - STO ####\n")

modulo = ingresar_modulo()
print("\n")

'''tabla = ingresar_tabla(modulo)
print("\n")'''

datos_descubiertos = ingresar_datos_descubiertos()
print("\n")

mensaje = ingresar_mensaje_encriptado()

# Cálculo de inversos multiplicativos
inversos_multiplicativos = inverso_multiplicativo_modular(tabla, modulo)
print("\n")

# Mostrar el mensaje desencriptado
print("#### Resultados de la desencriptación ####\n")

print("La formula de desencriptación es: X = ((Y - b) * inverso) MOD 66 \n\n")
print("X = se corresponde al valor del caracter desencriptado")
print("Y = se corresponde al valor del caracter encriptado")
print("inverso = es la clave que se busca para desencriptar el mensaje")
print("b = se corresponde con el termino independiente \n")

b = int(input("Para poder desencriptar el mensaje, por favor ingresar b (valor entero): "))

mostrar_mensaje_desencriptado(mensaje, b)

