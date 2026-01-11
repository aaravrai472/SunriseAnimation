"""
write a program to create a sunrise animation in python turtle
"""

import turtle
import time
import random

WIDTH, HEIGHT = 800, 600
T_WIDTH, T_HEIGHT = WIDTH // 2, HEIGHT // 2
RADIUS = 50

sky = turtle.Screen()
sky.setup(WIDTH, HEIGHT)
sky.tracer(0)  # Turn off auto-update for smoother animation
sky.colormode(255)  # Use RGB mode (0-255)

sun = turtle.Turtle()
sun.shape("circle")
sun.shapesize(2.5)
sun.penup()
sun.goto(0, -T_HEIGHT + 50)
sun.speed(0)

star = turtle.Turtle()
star.speed(0)
star.penup()
star.hideturtle()


def interpolate_color(color1, color2, factor):
	"""Interpolate between two RGB colors. Factor is 0-1"""
	r = color1[0] + (color2[0] - color1[0]) * factor
	g = color1[1] + (color2[1] - color1[1]) * factor
	b = color1[2] + (color2[2] - color1[2]) * factor
	return (int(r), int(g), int(b))


def smooth_move(target_y, steps=60):
	"""Move sun smoothly to target Y position"""
	current_y = sun.ycor()
	step_size = (target_y - current_y) / steps

	for _ in range(steps):
		sun.sety(sun.ycor() + step_size)
		sky.update()
		time.sleep(0.02)


def smooth_transition(bg_start, bg_end, sun_start, sun_end, target_y, star_color=None, steps=60):
	"""Smoothly transition colors and position"""
	current_y = sun.ycor()
	step_size = (target_y - current_y) / steps

	for i in range(steps):
		factor = i / steps

		# Update colors
		new_bg = interpolate_color(bg_start, bg_end, factor)
		new_sun = interpolate_color(sun_start, sun_end, factor)
		sky.bgcolor(new_bg)
		sun.color(new_sun)

		# Move sun
		sun.sety(current_y + step_size * i)

		# Update stars if needed
		if star_color and i % 10 == 0:
			paint_star(star_color, alpha=1-factor if factor < 0.5 else factor)

		sky.update()
		time.sleep(0.02)


def paint_star(hexd, alpha=1.0):
	star.clear()
	star.color(hexd)
	num_stars = int(20 * alpha)
	for i in range(num_stars):
		x, y = random.randint(-T_WIDTH, T_WIDTH), random.randint(-T_HEIGHT, T_HEIGHT)
		star.goto(x, y)
		star.dot(5)



if __name__ == '__main__':
	# Start: Morning (sun at top)
	sky.bgcolor((0, 151, 201))
	sun.color((249, 215, 28))
	sun.goto(0, T_HEIGHT - 100)
	sky.update()
	time.sleep(1)

	# Transition: Morning to Mid-Morning (sun descends, stars start appearing)
	smooth_transition((0, 151, 201), (0, 191, 255), (249, 215, 28), (249, 215, 28),
					  T_HEIGHT - 200, star_color="white", steps=60)
	time.sleep(2)

	# Transition: Mid-Morning to Night (sun sets below horizon with more stars)
	smooth_transition((0, 191, 255), (0, 44, 59), (249, 215, 28), (64, 57, 14),
					  -T_HEIGHT + 50, star_color="white", steps=120)
	time.sleep(1)

	turtle.done()
