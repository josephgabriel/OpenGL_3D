from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

largura = 800
altura = 600

modo_camera = 0


def menu():
    print("\nMENU")
    print("1 - Visao Frontal")
    print("2 - Visao Superior")
    print("3 - Visao Lateral")


def configurar_camera():
    global modo_camera

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(60, largura / altura, 1, 100)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # FRONTAL
    if modo_camera == 0:
        glClearColor(0.2, 0.2, 0.8, 1.0)

        gluLookAt(
            0, -12, 6,
            0, 0, 2,
            0, 0, 1
        )

    # SUPERIOR
    elif modo_camera == 1:
        glClearColor(0.2, 0.8, 0.2, 1.0)

        gluLookAt(
            0, 0, 15,
            0, 0, 0,
            0, 1, 0
        )

    # LATERAL
    elif modo_camera == 2:
        glClearColor(0.8, 0.2, 0.2, 1.0)

        gluLookAt(
            12, 0, 6,
            0, 0, 2,
            0, 0, 1
        )


def desenhar_piramide():
    raio = 3
    altura_piramide = 6

    vertices = []

    # base pentagonal
    for i in range(5):
        angulo = math.radians(i * 72)

        x = raio * math.cos(angulo)
        y = raio * math.sin(angulo)

        vertices.append((x, y, 0))

    apice = (0, 0, altura_piramide)

    glBegin(GL_POLYGON)

    glColor3f(0.7, 0.5, 0.2)

    for vertice in vertices:
        glVertex3f(*vertice)

    glEnd()

    # faces
    glBegin(GL_TRIANGLES)

    cores = [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 0),
        (1, 0, 1)
    ]

    for i in range(5):
        glColor3f(*cores[i])

        v1 = vertices[i]
        v2 = vertices[(i + 1) % 5]

        glVertex3f(*v1)
        glVertex3f(*v2)
        glVertex3f(*apice)

    glEnd()


def desenhar():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    configurar_camera()

    desenhar_piramide()

    glutSwapBuffers()

def teclado(tecla, x, y):
    global modo_camera

    tecla = tecla.decode("utf-8")

    if tecla == '1':
        modo_camera = 0
        print("\n>> Visao Frontal")

    elif tecla == '2':
        modo_camera = 1
        print("\n>> Visao Superior")

    elif tecla == '3':
        modo_camera = 2
        print("\n>> Visao Lateral")

    elif ord(tecla) == 27:
        print("\nEncerrando...")
        glutLeaveMainLoop()

    menu()

    glutPostRedisplay()

def inicializar():
    glEnable(GL_DEPTH_TEST)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(largura, altura)

glutCreateWindow(b"Piramide de Pentagar")

inicializar()

menu()

glutDisplayFunc(desenhar)
glutKeyboardFunc(teclado)

glutMainLoop()