from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

modo_camera = 0

largura = 800
altura = 600

def menu():
    print("\nMENU")
    print("1 - Visao Frontal")
    print("2 - Visao Lateral")
    print("3 - Visao Superior")

def configurar_camera():
    global modo_camera

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(60, largura / altura, 1, 100)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Visao Frontal
    if modo_camera == 0:
        glClearColor(0.2, 0.2, 0.8, 1.0)  # azul
        gluLookAt(
            0, 0, 10,
            0, 0, 0,
            0, 1, 0 
        )

    # Visao Lateral
    elif modo_camera == 1:
        glClearColor(0.2, 0.8, 0.2, 1.0)  # verde
        gluLookAt(
            10, 0, 0,
            0, 0, 0,
            0, 1, 0
        )

    # Visao Superior
    elif modo_camera == 2:
        glClearColor(0.8, 0.2, 0.2, 1.0)  # vermelho
        gluLookAt(
            0, 10, 0,
            0, 0, 0,
            0, 0, -1
        )

def desenhar():
    configurar_camera()

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glColor3f(1, 1, 1)

    # Cone
    glutWireCone(
        2,
        5,
        30,
        30 
    )

    glutSwapBuffers()

def teclado(tecla, x, y):
    global modo_camera

    tecla = tecla.decode("utf-8")

    if tecla == '1':
        modo_camera = 0

    elif tecla == '2':
        modo_camera = 1

    elif tecla == '3':
        modo_camera = 2

    glutPostRedisplay()

def inicializar():
    glEnable(GL_DEPTH_TEST)
    menu()

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(largura, altura)

glutCreateWindow(b"Torre do Vortice")

inicializar()

glutDisplayFunc(desenhar)
glutKeyboardFunc(teclado)

glutMainLoop()