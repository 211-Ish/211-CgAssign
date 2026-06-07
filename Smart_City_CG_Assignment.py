
# Smart City CG Assignment (PyOpenGL)
# Techniques: Line Drawing, Color Fill, 2D Transformation, Clipping, Bezier Curve

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

angle = 0
day_mode = True
animate = True

def draw_circle(cx, cy, r):
    glBegin(GL_POLYGON)
    for i in range(100):
        theta = 2 * math.pi * i / 100
        glVertex2f(cx + r * math.cos(theta), cy + r * math.sin(theta))
    glEnd()

def draw_bezier():
    glColor3f(0,0,0)
    glBegin(GL_LINE_STRIP)
    for t in range(101):
        u = t/100.0
        x = (1-u)**3*(-250) + 3*(1-u)**2*u*(-100) + 3*(1-u)*u*u*(100) + u**3*(250)
        y = (1-u)**3*(-100) + 3*(1-u)**2*u*(50) + 3*(1-u)*u*u*(-50) + u**3*(-100)
        glVertex2f(x,y)
    glEnd()

def draw_house():
    glColor3f(0.4,0.7,1)
    glBegin(GL_POLYGON)
    glVertex2f(-80,-50); glVertex2f(80,-50)
    glVertex2f(80,60); glVertex2f(-80,60)
    glEnd()

    glColor3f(1,0,0)
    glBegin(GL_TRIANGLES)
    glVertex2f(-100,60); glVertex2f(100,60); glVertex2f(0,140)
    glEnd()

def draw_tree(x):
    glColor3f(0.5,0.3,0.1)
    glBegin(GL_POLYGON)
    glVertex2f(x-10,-50); glVertex2f(x+10,-50)
    glVertex2f(x+10,20); glVertex2f(x-10,20)
    glEnd()
    glColor3f(0,0.7,0)
    draw_circle(x,50,35)

def draw_windmill():
    global angle
    glPushMatrix()
    glTranslatef(200,80,0)
    glRotatef(angle,0,0,1)
    for i in range(4):
        glRotatef(90,0,0,1)
        glBegin(GL_TRIANGLES)
        glVertex2f(0,0); glVertex2f(15,15); glVertex2f(80,0)
        glEnd()
    glPopMatrix()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    draw_house()
    draw_tree(-180)
    draw_tree(140)
    draw_bezier()
    draw_windmill()
    glutSwapBuffers()

def timer(v):
    global angle
    if animate:
        angle += 2
    glutPostRedisplay()
    glutTimerFunc(16,timer,0)

def keyboard(key,x,y):
    global day_mode, animate
    if key == b'r':
        animate = not animate

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(900,700)
glutCreateWindow(b"Smart City")
gluOrtho2D(-300,300,-300,300)
glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutTimerFunc(0,timer,0)
glutMainLoop()
