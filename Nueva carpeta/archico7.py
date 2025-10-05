import re
class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre.strip().title()
        self.salario = float(salario)
        self.cargo = cargo.strip().title()
    
    def __str__(self):
        return f"{self.nombre} - {self.cargo} - ${self.salario:,.2f}"
def leer_empleados(archivo):
    empleados = []
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            for linea in f:
                if linea.strip() and not linea.startswith('#'):
                    partes = [p.strip() for p in linea.split(',')]
                    if len(partes) == 3:
                        try:
                            empleados.append(Empleado(*partes))
                        except:
                            print(f"Error en línea: {linea.strip()}")
        return empleados
    except FileNotFoundError:
        print(f"Error: Archivo {archivo} no encontrado")
        return []

def buscar_empleados(empleados, texto, campo='nombre'):
    texto = texto.lower()
    return [emp for emp in empleados if texto in getattr(emp, campo).lower()]
def mostrar_empleados(empleados, titulo="LISTA DE EMPLEADOS"):
    print(f"\n{titulo}\n" + "=" * 50)
    for i, emp in enumerate(empleados, 1):
        print(f"{i}. {emp}")

def calcular_estadisticas(empleados):
    if not empleados: return {}
    salarios = [emp.salario for emp in empleados]
    return {
        'total': len(empleados),
        'promedio': sum(salarios) / len(salarios),
        'maximo': max(salarios),
        'minimo': min(salarios),
        'total_nomina': sum(salarios)
    }
if __name__ == "__main__":
    empleados = leer_empleados("empleados.txt")
    
    if empleados:
        mostrar_empleados(empleados)
        
        stats = calcular_estadisticas(empleados)
        print(f"\nEstadísticas:")
        print(f"Total: {stats['total']} empleados")
        print(f"Salario promedio: ${stats['promedio']:,.2f}")
        print(f"Total nómina: ${stats['total_nomina']:,.2f}")
        
        if gerentes := buscar_empleados(empleados, "gerente", "cargo"):
            mostrar_empleados(gerentes, "GERENTES ENCONTRADOS")
    else:
        print("No se encontraron empleados")