class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo.strip().title()
        self.autor = autor.strip().title()
        try:
            self.anio = int(anio)
        except ValueError:
            raise ValueError("El año debe ser un número entero.")
    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.anio})"
def guardar_libros_en_archivo(libros, nombre_archivo):
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for libro in libros:
                archivo.write(str(libro) + "\n")
        print(f"Se guardaron {len(libros)} libros en '{nombre_archivo}'.")
    except IOError as e:
        print(f"Error al guardar el archivo: {e}")
def crear_lista_libros():
    return [
        Libro("Cien años de soledad", "Gabriel García Márquez", 1967),
        Libro("La ciudad y los perros", "Mario Vargas Llosa", 1963),
        Libro("Rayuela", "Julio Cortázar", 1963),
        Libro("El túnel", "Ernesto Sabato", 1948),
        Libro("Pedro Páramo", "Juan Rulfo", 1955)
    ]
def main():
    libros = crear_lista_libros()
    guardar_libros_en_archivo(libros, "libros.txt")
if __name__ == "__main__":
    main()