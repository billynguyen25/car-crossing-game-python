from turtle import Screen
from cars import Cars
from user import User
from level import Level
import time

TIME_SLEEP_DURATION = 0.1

screen = Screen()
screen.setup(width=500, height=500)
screen.tracer(0)

cars = Cars()
user = User()
level = Level()
cars.car_positions()

screen.listen()
screen.onkey(fun=user.move, key="Up")



game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(TIME_SLEEP_DURATION)
    cars.cars_moving()

    for i in range(0, len(cars.car_list)):
        if cars.car_list[i].xcor() <= -250:
            cars.reset_car(i)
        if cars.car_list[i].distance(user) < 20:
            game_is_on = False
            level.game_over()

    if user.ycor() >= 250:
        user.reset_user()
        level.level_change()
        cars.finish_reset()
        TIME_SLEEP_DURATION -= 0.01







screen.exitonclick()