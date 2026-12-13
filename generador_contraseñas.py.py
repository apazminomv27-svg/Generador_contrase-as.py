import secrets
import string

# Conjunto de contraseñas generadas
contraseñas_generadas = set()

def generar_contraseña(longitud):
    if longitud < 4:
        return None

    #Caracteres disponibles 
    mayusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    numeros = string.digits
    simbolos = "!@#$%&*?"

    #Garantizar al menos un caracter de cada tipo
    caracteres = [secrets.choice(mayusculas), secrets.choice(minusculas), secrets.choice(numeros), secrets.choice(simbolos) ]

    todos = mayusculas + minusculas + numeros + simbolos

    # Completar la longitud solicitada
    for i in range(longitud - 4):

        caracteres.append(secrets.choice(todos))

        # Mezclar los caracteres de forma segura
        for i in range(len(caracteres) - 1, 0, -1):
            j = secrets.randbelow(i + 1) 
            caracteres[i], caracteres[j] = caracteres[j], caracteres[i]

        return " ".join(caracteres)

print("===================================")
print(" GENERADOR SEGURO DE CONTRASEÑAS ")
print("===================================")

while True:
    try:
        longitud = int(input("Ingrese la longitud(minimo 4): "))

        if longitud < 4:
            print ("Error: ingrese al menos 4 caracteres. ")
            continue

        contraseña = generar_contraseña(longitud)
        # Evitar duplicados en esta ejecucion
        while contraseña in contraseñas_generadas: 
            contraseña = generar_contraseña(longitud) 

            contraseñas_generadas.add(contraseña)
        print("\nContraseña generada:", contraseña)
        print("Longitud:", len(contraseña))
        print("Contraseñas unicas generadas:", len(contraseñas_generadas))

        continuar = input("\n¿Desea generar otra? (s/n): ").lower()

        if continuar != "s":
            print("\nGracias por utilizar el generador.")
            break

    except ValueError:
        print("Error: debe ingresar un numero entero.")


