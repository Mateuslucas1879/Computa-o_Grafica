import py5

py5.translate(90, 90)        # volta ao estado anterior
py5.rotate(py5.radians(45))         # gira 45 graus
py5.scale(3)                       # dobra o tamanho


py5.push()
py5.translate(90, 90)
py5.rotate(py5.radians(45))
py5.rect()
py5.pop()            # volta ao estado anterior