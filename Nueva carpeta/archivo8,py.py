class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre.strip().title()
        self.cargo = cargo.strip().title()

        try:
            salario = float(salario)
            if salario < 0:
                raise ValueError("El salario no puede ser negativo.")
            self.salario = salario
        except (ValueError, TypeError) as e:
            print(f"Error al asignar salario a {self.nombre}: {e}")
            self.salario = 0.0
    def __str__(self):
        return f"{self.nombre} - {self.cargo} - ${self.salario:,.2f}"
class GrupoEmpleados:
    def __init__(self):
        self.empleados = []
    def agregar_empleados(self, lista):
        self.empleados.extend(lista)
    def mostrar_empleados(self):
        if not self.empleados:
            print("No hay empleados para mostrar.")
            return
        for i, emp in enumerate(self.empleados, 1):
            print(f"{i:2d}. {emp}")
    def mostrar_estadisticas(self):
        try:
            if not self.empleados:
                raise ValueError("No hay empleados para calcular estadísticas.")

            salarios = [e.salario for e in self.empleados]
            print("\nESTADÍSTICAS DEL GRUPO")
            print(f"Total: {len(salarios)}")
            print(f"Promedio: ${sum(salarios)/len(salarios):,.2f}")
            print(f"Máximo: ${max(salarios):,.2f}")
            print(f"Mínimo: ${min(salarios):,.2f}")
            print(f"Total nómina: ${sum(salarios):,.2f}")
        except ValueError as e:
            print(f"Error: {e}")
def main():
    try:
        empleados = [
            Empleado("Juan Perez", 50000, "Gerente"),
            Empleado("Maria Garcia", 45000, "Analista"),
            Empleado("Carlos Lopez", 35000, "Desarrollador"),
            Empleado("Ana Martinez", 40000, "Disenadora"),
            Empleado("Pedro Rodriguez", 38000, "Desarrollador"),
            Empleado("Laura Sanchez", 42000, "Analista")
        ]
        grupo = GrupoEmpleados()
        grupo.agregar_empleados(empleados)
        grupo.mostrar_empleados()
        grupo.mostrar_estadisticas()
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
if __name__ == "__main__":
    main()