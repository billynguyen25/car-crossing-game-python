from turtle import Turtle


class Level(Turtle):

    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.color("black")
        self.penup()
        self.goto(-210, 220)
        self.write(f"Level: {self.level}", align="center", font=('Arial', 15, "normal"))

    def level_change(self):
        self.clear()
        self.level += 1
        self.write(f"Level: {self.level}", align="center", font=('Arial', 15, "normal"))

    def game_over(self):
        self.clear()
        self.goto(0, 0)
        self.write(f"GAME OVER\n YOU MADE IT TO LEVEL {self.level}", align="center", font=('Arial', 20, "normal"))