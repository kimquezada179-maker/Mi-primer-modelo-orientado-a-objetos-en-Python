class libro :
 def __init__(self, genero, titulo, autor, idioma,paginas):
  self.genero = genero
  self.titulo = titulo
  self.autor = autor
  self.idioma = idioma
  self.paginas = paginas 
  self.leidas = 0

 def descripcion(self):
  return (f"El libro es de {self.genero} titulo {self.titulo} autor {self.autor} y de idioma {self.idioma}")

 def leer(self, cantidad):
  self.leidas = self.leidas + cantidad
  return (f"Ha leido {self.leidas} de {self.paginas}")

libro1 = libro("Romance", "Boulevard", "Flor M Salvador", "Español", 360)
print(libro1.descripcion())
print(libro1.leer(88))