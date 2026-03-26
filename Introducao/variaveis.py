import py5

def setup():
    py5.size(400,400)


def draw():
    py5.background(200)
    py5.rect(py5.mouse_x,py5.mouse_y,50,50)


if __name__ == "__main__":
    py5.run_sketch()
