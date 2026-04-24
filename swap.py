import random
import warnings

"""
Función que lee la instancia en el fichero indicado.
Input:
    - path: Ruta al fichero con la instancia del problema.
Output:
    - size: Tamaño del problema.
    - mat: Matriz de preferencias del problema.
"""
def readInstance(path="preferences.dat"):
    try:
        mat = []
        with open(path,"r",encoding="utf-8") as txt:
            # Guarda el tamaño del problema
            size = int(next(txt))
            # Lee la instancia, fila por fila
            for line in txt:
                # Guarda los valores correspondientes a la fila actual
                vals = [int(x) for x in line.split(",")]
                mat.append(vals)
    except Exception as e:
        raise RuntimeError("Error al leer el fichero.") from e
    return(size,mat)

"""
Función que genera una solución aleatoria al problema.
Input: 
    - size: Tamaño del problema.
Output:
    Ordenación aleatoria de size números del 0 a size-1, sin duplicados.
"""
def randomSolution(size):
    # Crea una lista con los números del 0 a size-1
    solution = list(range(size))
    # Reordena aleatoriamente la lista
    random.shuffle(solution)
    return(solution)

"""
Función que comprueba si la solución indicada es una solución válida para el problema.
Input:
    - solution: Solución a validar.
    - size: Tamaño del problema.
Output:
    True si se trata de una solución válida, y False en caso contrario.
"""
def checkSolution(solution,size):
    if not isinstance(solution, list):
        warnings.warn("La solución debe de ser una lista de Python.")
        return(False)
    if len(solution) != size:
        warnings.warn(f"La solución debe de tener el mismo tamaño que el problema ({len(solution)}!={size}).")
        return(False)
    if set(solution) != set(range(size)):
        warnings.warn(f"La solución debe contener los números del 0 al {size-1}, sin duplicados.")
        return(False)
    return(True)


def points(a):
	(size, mat) = readInstance("./imput.txt")
	result = 0
	loosers = []
	for b in a:
		for l in loosers:
			result += mat[l][b]
		loosers.append(b)
	return result

sol= [95, 23, 162, 8, 155, 134, 58, 79, 21, 109, 126, 28, 26, 118, 57, 75, 96, 16, 72, 136, 101, 120, 12, 61, 119, 193, 122, 195, 112, 181, 154, 4, 169, 127, 93, 29, 34, 62, 88, 52, 69, 17, 165, 159, 116, 5, 99, 168, 45, 81, 108, 11, 158, 87, 172, 32, 198, 131, 38, 65, 25, 20, 124, 115, 22, 135, 40, 130, 82, 125, 114, 46, 170, 163, 107, 97, 105, 48, 160, 194, 197, 53, 15, 67, 102, 186, 152, 66, 191, 90, 24, 18, 103, 49, 121, 63, 35, 33, 64, 74, 148, 7, 157, 188, 27, 184, 189, 143, 59, 183, 142, 167, 129, 86, 37, 76, 85, 192, 91, 110, 176, 31, 190, 123, 56, 30, 173, 71, 60, 100, 9, 180, 73, 117, 150, 104, 55, 166, 151, 1, 138, 111, 153, 98, 47, 178, 41, 145, 133, 113, 185, 149, 68, 175, 146, 13, 177, 92, 50, 84, 164, 39, 161, 80, 196, 156, 171, 137, 2, 182, 10, 78, 83, 77, 174, 3, 132, 140, 147, 44, 54, 179, 36, 14, 94, 42, 141, 19, 89, 144, 199, 139, 187, 128, 106, 70, 43, 0, 6, 51]

p = points(sol)		
while (42):
	n1 = random.randint(0, len(sol) - 1)
	n2 = random.randint(0, len(sol) - 1)
	print(n1, n2)
	sol[n1], sol[n2] = sol[n2], sol[n1]
	np = points(sol)
	if np > p:
		print(np)
		print(sol)
	else:
		sol[n1], sol[n2] = sol[n2], sol[n1]
