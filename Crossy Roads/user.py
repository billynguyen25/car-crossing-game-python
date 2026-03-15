from turtle import Turtle


class User(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("turtle")
        self.color("black")
        self.goto(0, -230)
        self.setheading(90)
        self.shapesize(stretch_wid=0.9, stretch_len=0.9)

    def move(self):
        self.fd(5)

    def reset_user(self):
        self.goto(0, -230)
