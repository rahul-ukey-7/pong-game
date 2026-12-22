from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,coordinates):
        super().__init__()
        self.cor = coordinates
        self.create_paddle()

    def create_paddle(self):
        self.shape("square")
        self.color("white")
        self.turtlesize(stretch_wid=5,stretch_len=1)
        self.penup()
        self.goto(self.cor[0],self.cor[1])

    def down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(),new_y)

    def up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(),new_y)
