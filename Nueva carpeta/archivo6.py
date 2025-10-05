import re
from collections import Counter

def palabras_unicas(archivo_entrada, archivo_salida):
    try:
        with open(archivo_entrada, 'r', encoding='utf-8') as f: 
            texto = f.read().lower()
            palabras = re.findall(r'\b\w+\b', texto)
            conteo_palabras = Counter(palabras)
            palabras_que_aparecen_una_vez = [palabra for palabra, count in conteo_palabras.items() if count == 1]

        with open(archivo_salida, 'w', encoding='utf-8') as f_salida:
            for palabra in palabras_que_aparecen_una_vez:
                f_salida.write(palabra + '\n')

        print(f"Palabras únicas exportadas a '{archivo_salida}'")    

    except FileNotFoundError:
        print(f"Error: El archivo '{archivo_entrada}' no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error: {e}") 

def main():
    archivo_entrada = 'texto_archivo.txt'
    archivo_salida = 'palabras_unicas.txt'
    palabras_unicas(archivo_entrada, archivo_salida)

if __name__ == '__main__':
    main()