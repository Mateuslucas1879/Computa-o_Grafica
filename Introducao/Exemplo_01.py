import py5

cor = (100,100,255)

def setup():
    py5.size(500,500)
    py5.background(30)


def draw():
    # rastro suave
    py5.fill(30,30,30,25)
    py5.no_stroke()
    py5.rect(0,0,py5.width,py5.height)

    # círculo seguindo o mouse
    py5.fill(*cor)
    py5.stroke(255)
    py5.stroke_weight(2)
    py5.ellipse(py5.mouse_x, py5.mouse_y, 50, 50)

    # linha do centro ao mouse
    py5.stroke(255, 100, 100)
    py5.stroke_weight(1)
    py5.line(250, 250, py5.mouse_x, py5.mouse_y)


def mouse_pressed():
    global cor
    # muda a cor ao clicar
    cor = (
        py5.random_int(100, 255),
        py5.random_int(100, 255),
        py5.random_int(100, 255)
    )

def key_pressed():
    if py5.key == 'l':
        py5.background(30)  # limpa a tela

py5.run_sketch()
