matriz = [ [10, 15, 20], [6, 7, 14] ]

cantantes = [
   {"nombre": "Enrique Martin Morales", "pais": "Puerto Rico"},
   {"nombre": "Chayanne", "pais": "Puerto Rico"},
]

ciudades = {
   "México": ["Ciudad de México", "Guadalajara", "Monterrey"],
   "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
   {"latitud": 9.9355431, "longitud": -84.9399704}
]

def iterarDiccionario(lista):
   for diccionario in lista:
      for llave, valor in diccionario.items():
            print(f"{llave} - {valor}", end=", ")
      print()

iterarDiccionario(cantantes)  
iterarDiccionario(coordenadas)  

def iterarDiccionario2(llave,lista):
   for diccionario in lista:
      print(diccionario[llave])

iterarDiccionario2("nombre", cantantes)
iterarDiccionario2("pais", cantantes)
iterarDiccionario2("latitud", coordenadas)
iterarDiccionario2("longitud", coordenadas)

def imprimirInformacion(diccionario):
   for llave, valor in diccionario.items():
      print(len(valor), llave.upper())
      for elemento in valor:
         print(elemento)
         
imprimirInformacion(ciudades)















































