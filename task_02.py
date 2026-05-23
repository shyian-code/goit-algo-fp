import turtle
import math

def draw_pythagoras_tree(t, branch_length, level, angle=45):
    if level == 0:
        return
    
    t.forward(branch_length)
    position = t.position()
    heading = t.heading()
    
    # Ліва гілка
    t.left(angle)
    draw_pythagoras_tree(t, branch_length * math.cos(math.radians(angle)), level - 1, angle)
    
    t.setposition(position)
    t.setheading(heading)
    
    # Права гілка
    t.right(90 - angle)
    draw_pythagoras_tree(t, branch_length * math.sin(math.radians(angle)), level - 1, angle)
    
    t.setposition(position)
    t.setheading(heading)

def main():
    try:
        level = int(input("Введіть рівень рекурсії: "))
    except ValueError:
        print("Введіть ціле число.")
        return

    screen = turtle.Screen()
    t = turtle.Turtle()
    t.speed('fastest')
    t.left(90)
    t.penup()
    t.backward(200)
    t.pendown()
    
    draw_pythagoras_tree(t, 150, level)
    screen.mainloop()

if __name__ == "__main__":
    main()