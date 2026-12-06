#Fase5_Evaluación_Final_POA
#Problema 4: Videoteca Digital 
#Fundamentos de Programación_213022_322
#Nombre: Maria Alejandra Sarmiento Palomino 
#Programa: Ingeniería de Sistemas

# R1. Crear una matriz con mínimo 7 películas.

peliculas = [
    ["Interestelar", 2014, 8.7, "Ciencia ficcion"],
    ["Inception", 2010, 8.8, "Ciencia ficcion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Avatar", 2009, 7.9, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["The Batman", 2022, 7.8, "Accion"]
]


# R2. Mostrar los datos almacenados en la matriz de películas.

print("           VIDEOTECA DIGITAL     ")

for pelicula in peliculas:
    print(pelicula)


# R3. Definir el umbral mínimo de calificación.

umbral_calificacion = 8.0


# R4. Definir el año límite de lanzamiento.

anio_limite = 2010


# R5. Implementar una función para contar las películas
# que cumplen los criterios establecidos.

def contar_peliculas(peliculas, umbral_calificacion, anio_limite):

    contador = 0

    for pelicula in peliculas:

        anio = pelicula[1]
        calificacion = pelicula[2]

        # R6. Evaluar simultaneamente las condiciones
        # de calificación y año de lanzamiento.

        if calificacion >= umbral_calificacion and anio >= anio_limite:

            # R7. Incrementar el contador cuando
            # ambas condiciones se cumplen.

            contador += 1

    return contador


# R8. Llamar a la función, obtener el resultado
# y mostrar el total de peliculas que cumplen
# ambos criterios.

total_peliculas = contar_peliculas(
    peliculas, umbral_calificacion, anio_limite
)

print()
print("           RESULTADO DE LA VIDEOTECA DIGITAL   ")
print("Calificacion minima:", umbral_calificacion)
print("Año limite:", anio_limite)
print("Total de peliculas que cumplen con ambos criterios:", total_peliculas)
