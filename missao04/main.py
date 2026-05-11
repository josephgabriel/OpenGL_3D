from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

largura = 800
altura = 600

modo_camera = 0


vertices = [

    # Frente
    (-1, -6,  1),  # 0
    ( 1, -6,  1),  # 1
    ( 1,  5,  1),  # 2
    (-1,  5,  1),  # 3

    (-4,  0,  1),  # 4
    ( 4,  0,  1),  # 5
    ( 4,  2,  1),  # 6
    (-4,  2,  1),  # 7

    # Tras
    (-1, -6, -1),  # 8
    ( 1, -6, -1),  # 9
    ( 1,  5, -1),  # 10
    (-1,  5, -1),  # 11

    (-4,  0, -1),  # 12
    ( 4,  0, -1),  # 13
    ( 4,  2, -1),  # 14
    (-4,  2, -1),  # 15
]

faces = [

    (0, 1, 2, 3),
    (4, 5, 6, 7),

    (8, 9, 10, 11),
    (12, 13, 14, 15),

    (0, 1, 9, 8),
    (1, 2, 10, 9),
    (2, 3, 11, 10),
    (3, 0, 8, 11),

    (4, 5, 13, 12),
    (5, 6, 14, 13),
    (6, 7, 15, 14),
    (7, 4, 12, 15),
]

cores = [
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 0),
    (1, 0, 1),
    (0, 1, 1),
]


def menu():
    print("\nMENU")
    print("1 - Visao Frontal")
    print("2 - Visao Lateral")
    print("3 - Visao Superior")
    print("4 - Visao Inclinada")


def desenhar_objeto():
    glBegin(GL_QUADS)

    for i, face in enumerate(faces):
        glColor3f(*cores[i % len(cores)])

        for vertice in face:
            glVertex3f(*vertices[vertice])

    glEnd()


def configurar_camera():
    global modo_camera

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(100, largura / altura, 1, 100)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    if modo_camera == 0:
        glClearColor(0.2, 0.2, 0.8, 1.0)

        gluLookAt(
            0, 0, 10,
            0, 0, 0,
            0, 1, 0
        )

    elif modo_camera == 1:
        glClearColor(0.2, 0.8, 0.2, 1.0)

        gluLookAt(
            10, 0, 0,
            0, 0, 0,
            0, 1, 0
        )

    elif modo_camera == 2:
        glClearColor(0.8, 0.2, 0.2, 1.0)

        gluLookAt(
            0, 10, 0,
            0, 0, 0,
            0, 0, -1
        )

    elif modo_camera == 3:
        glClearColor(0.4, 0.2, 0.6, 1.0)

        gluLookAt(
            8, 8, 8,
            0, 0, 0,
            0, 1, 0
        )


def desenhar():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    configurar_camera()

    desenhar_objeto()

    glutSwapBuffers()


def teclado(tecla, x, y):
    global modo_camera

    tecla = tecla.decode("utf-8")

    if tecla == '1':
        modo_camera = 0
        print("\n>> Visao Frontal")

    elif tecla == '2':
        modo_camera = 1
        print("\n>> Visao Lateral")

    elif tecla == '3':
        modo_camera = 2
        print("\n>> Visao Superior")

    elif tecla == '4':
        modo_camera = 3
        print("\n>> Visao Inclinada")

    elif ord(tecla) == 27:
        glutLeaveMainLoop()

    menu()

    glutPostRedisplay()


def inicializar():
    glEnable(GL_DEPTH_TEST)


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(largura, altura)

glutCreateWindow(b"A Forja das Formas")

inicializar()

menu()

glutDisplayFunc(desenhar)
glutKeyboardFunc(teclado)

glutMainLoop()