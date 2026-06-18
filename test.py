import turtle
t = turtle.Turtle()
t.speed(0)
screen = turtle.Screen()
list_field = [
    # ряд номер 1
    [-150, 150], #клітинка 0
    [-50, 150], #клітинка 1
    [50, 150], #клітинка 2
    # ряд номер 2
    [-150,50], #клітинка 3
    [-50, 50], #клітинка 4
    [50, 50], #клітинка 5
    # ряд номер 3
    [-150, -50], #клітинка 6
    [-50, -50], #клітинка 7
    [50, -50] #клітинка 8
    
]
list_cells = [
    0,0,0,
    0,0,0,
    0,0,0,
]
x = 0
y = 0

turn = ["cross"]

def cross(x,y):
     t.penup()
     t.goto(x+50,y-100)
     t.pendown()
     t.circle(50)
     turn[0] = "cross"
def krest(x,y):
     t.penup()
     t.goto(x,y)
     t.pendown()
     t.goto(x+100, y-100)
     t.goto(x+100, y)
     t.goto(x, y-100)
     turn[0] = "zero"

def draw(x, y, number_cell):
     if turn[0]=="cross":
          krest(x, y)
          list_cells[number_cell] = 1
     else:
          cross(x,y)
          list_cells[number_cell] = 2









x = 0
y = 0
t.penup()
t.goto(-150, 150)
t.pendown()
def kvadrat():
    for kvad in range(4):
        t.forward(100)
        t.right(90)
kvadrat()
t.forward(100)
kvadrat()
t.forward(100)
kvadrat()
t.penup()
t.goto(-150, 50)
t.pendown()
kvadrat()
t.forward(100)
kvadrat()
t.forward(100)
kvadrat()
t.penup()
t.goto(-150, -50)
t.pendown()
kvadrat()
t.forward(100)
kvadrat()
t.forward(100)
kvadrat()
t.penup()
t.goto(-150, 150)
t.pendown()









def click(x, y):
    if x > list_field[0][0] and x < list_field[1][0] and y < list_field[0][1] and y > list_field[3][1]:
     if list_cells[0]==0:
            draw(x=list_field[0][0], y=list_field[0][1], number_cell=0)



    if x > list_field[1][0] and x < list_field[2][0] and y < list_field[1][1] and y > list_field[4][1]:
     if list_cells[1]==0:
          
         draw(x=list_field[1][0],y=list_field[1][1], number_cell=1)
         list_cells[1] = 1




    if x > list_field[2][0] and x < list_field[2][0] +100 and y < list_field[2][1] and y > list_field[5][1]:
     if list_cells[2]==0:
          
         draw(x=list_field[2][0],y=list_field[2][1],number_cell=2)
         list_cells[2] = 1





    if x > list_field[3][0] and x < list_field[4][0] and y < list_field[3][1] and y > list_field[6][1]:
     if list_cells[3]==0:
          
         draw(x=list_field[3][0],y=list_field[3][1],number_cell=3)
         list_cells[3] = 1






    if x > list_field[4][0] and x < list_field[5][0] and y < list_field[4][1] and y > list_field[7][1]:
     if list_cells[4]==0:
          
         draw(x=list_field[4][0],y=list_field[4][1],number_cell=4)
         list_cells[4] = 1






    if x > list_field[5][0] and x < list_field[5][0] +100 and y < list_field[5][1] and y > list_field[8][1]:
     if list_cells[5]==0:
          
         draw(x=list_field[5][0],y=list_field[5][1],number_cell=5)
         list_cells[5] = 1






    if x > list_field[6][0] and x < list_field[7][0] and y < list_field[6][1] and y > list_field[6][1] -100:
     if list_cells[6]==0:
          
         draw(x=list_field[6][0],y=list_field[6][1],number_cell=6)
         list_cells[6] = 1
     






    if x > list_field[7][0] and x < list_field[8][0] and y < list_field[7][1] and y > list_field[7][1] -100:
     if list_cells[7]==0:
          
         draw(x=list_field[7][0],y=list_field[7][1],number_cell=7)
         list_cells[7] = 1





    if x > list_field[8][0] and x < list_field[8][0] +100 and y < list_field[8][0] and y > list_field[8][1] -100:
     if list_cells[8]==0:
          
         draw(x=list_field[8][0],y=list_field[8][1],number_cell=8)
         list_cells[8] = 1











screen.onclick(click)










turtle.mainloop()