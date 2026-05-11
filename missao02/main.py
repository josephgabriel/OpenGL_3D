from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

largura = 800
altura = 600

modo_camera = 0


def menu():
    print("\nMENU")
    print("1 - Visao Frontal")
    print("2 - Visao Lateral")
    print("3 - Visao Inclinada")


def configurar_camera():
    global modo_camera

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(60, largura / altura, 1, 100)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Frontal
    if modo_camera == 0:
        glClearColor(0.2, 0.2, 0.8, 1.0)

        gluLookAt(
            0, 0, 15,
            0, 0, 0,
            0, 1, 0
        )

    # Lateral
    elif modo_camera == 1:
        glClearColor(0.2, 0.8, 0.2, 1.0)

        gluLookAt(
            15, 0, 0,
            0, 0, 0,
            0, 1, 0
        )

    # Inclinada
    elif modo_camera == 2:
        glClearColor(0.8, 0.2, 0.2, 1.0)

        gluLookAt(
            12, 10, 12,
            0, 0, 0,
            0, 1, 0
        )

def desenhar_paralelepipedo():
    glBegin(GL_QUADS)

    # Rosto
    glColor3f(1, 0, 0)
    glVertex3f(-2, -1,  2)
    glVertex3f( 2, -1,  2)
    glVertex3f( 2,  1,  2)
    glVertex3f(-2,  1,  2)

    # Bunda
    glColor3f(0, 1, 0)
    glVertex3f(-2, -1, -2)
    glVertex3f(-2,  1, -2)
    glVertex3f( 2,  1, -2)
    glVertex3f( 2, -1, -2)

    # Orelha esquerda
    glColor3f(0, 0, 1)
    glVertex3f(-2, -1, -2)
    glVertex3f(-2, -1,  2)
    glVertex3f(-2,  1,  2)
    glVertex3f(-2,  1, -2)

    # Orelha direita
    glColor3f(1, 1, 0)
    glVertex3f(2, -1, -2)
    glVertex3f(2,  1, -2)
    glVertex3f(2,  1,  2)
    glVertex3f(2, -1,  2)

    # Couro cabeludo
    glColor3f(1, 0, 1)
    glVertex3f(-2, 1, -2)
    glVertex3f(-2, 1,  2)
    glVertex3f( 2, 1,  2)
    glVertex3f( 2, 1, -2)

    # Barriga
    glColor3f(0, 1, 1)
    glVertex3f(-2, -1, -2)
    glVertex3f( 2, -1, -2)
    glVertex3f( 2, -1,  2)
    glVertex3f(-2, -1,  2)

    glEnd()

def desenhar():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    configurar_camera()

    desenhar_paralelepipedo()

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
        print("\n>> Visao Inclinada")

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

glutCreateWindow(b"Bloco de Pedra de Koralon")

inicializar()

menu()

glutDisplayFunc(desenhar)
glutKeyboardFunc(teclado)

glutMainLoop()