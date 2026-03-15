from turtle import Turtle
import random

COLORS = ["red", "pink", "purple", "black", "green", "blue", "yellow"]


class Cars(Turtle):
    def __init__(self):
        super().__init__()
        self.car_list = []
        self.cars_create()
        self.hideturtle()
        self.x_coord = 250
        self.speed("fastest")

    def cars_create(self):
        for i in range(10):
            car = Turtle()
            car.penup()
            car.shape("square")
            car.shapesize(stretch_wid=0.8, stretch_len=1.5)
            car.color(random.choice(COLORS))
            car.setheading(180)
            self.car_list.append(car)

    def car_positions(self):
        for car in self.car_list:
            random_y = random.randint(-230, 230)
            car.goto(self.x_coord, random_y)

    def cars_moving(self):
        for car in self.car_list:
            random_steps = random.randint(0, 10)
            car.fd(random_steps)

    def reset_car(self, car_number):
        random_y = random.randint(-230, 230)
        self.car_list[car_number].goto(self.x_coord, random_y)

    def finish_reset(self):
        for car in self.car_list:
            car.goto(250, car.ycor())


