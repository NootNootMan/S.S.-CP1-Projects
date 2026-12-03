# SS, Period-1, Maze Generator
import random
import turtle as t

# Size of cell and starting position
cell_size = 50
start_x = -150
start_y = 150

#Screen setup
def setup_screen():
    screen = t.Screen()
    screen.tracer(0)
    wall = t.Turtle()
    wall.color('black')
    wall.hideturtle()
    wall.speed(0)
    return screen, wall

#Carved path
def carve_path(grid):
    row = 0
    col = 0
    grid[row][col] = 0

    while row != 5 or col != 5:
        moves = []
        if col < 5:
            moves.append('right')
        if row < 5:
            moves.append('down')

        choice = random.choice(moves)
        if choice == 'right':
            col = col + 1
        if choice == 'down':
            row = row + 1

        grid[row][col] = 0

#Generating maze
def generate_maze():
    grid = []
    for r in range(6):
        row_list = []
        for c in range(6):
            row_list.append(-1)
        grid.append(row_list)

    carve_path(grid)

    for row in range(6):
        for col in range(6):
            if grid[row][col] == -1:
                chance = random.randint(1, 10)
                if chance <= 4:
                    grid[row][col] = 1
                else:
                    grid[row][col] = 0
    return grid

# Drawing the squares
def draw_square(pen, x, y, color):
    pen.penup()
    pen.setpos(x, y)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()
    for i in range(4):
        pen.forward(cell_size)
        pen.right(90)
    pen.end_fill()

#Making the maze
def draw_maze(pen, grid):
    for row in range(6):
        for col in range(6):
            x = start_x + (col * cell_size)
            y = start_y - (row * cell_size)

            if row == 0 and col == 0:
                draw_square(pen, x, y, 'green')
            elif row == 5 and col == 5:
                draw_square(pen, x, y, 'red')
            elif grid[row][col] == 1:
                draw_square(pen, x, y, 'black')
            else:
                draw_square(pen, x, y, 'white')

#All together
def main():
    screen, wall = setup_screen()
    maze = generate_maze()
    draw_maze(wall, maze)

    player = t.Turtle()
    player.color('blue')
    player.shape('turtle')
    player.speed(1.5)
    player.penup()
    row = 0
    col = 0
    player.setpos(-125, 125)
    player.pendown()

    screen.update()
    screen.tracer(1)

    while True:
        # Movements
        move = input("Wasd to move:")
        if move == 'd':
            player.setheading(0)
            col = col + 1
            player.forward(50)
        elif move == 'a':
            player.setheading(180)
            col = col - 1
            player.forward(50)
        elif move == 'w':
            player.setheading(90)
            row = row - 1
            player.forward(50)
        elif move == 's':
            player.setheading(270)
            row = row + 1
            player.forward(50)
        else:
            print("Try again")
            continue

        # Win and wall touch conditions
        if row < 0 or row > 5 or col < 0 or col > 5 or maze[row][col] == 1:
            player.hideturtle()
            print("You touched a wall! The wall attaches to the turtle. You die!")
            break
        if row == 5 and col == 5:
            print("You win!!!")
            break

    t.done()

main()
