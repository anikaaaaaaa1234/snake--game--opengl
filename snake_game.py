from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# ===== Window & World Settings =====
WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500

# Grid-based world:
CELL_SIZE = 20  # size of one snake segment
GRID_COLS = 24  # number of cells horizontally
GRID_ROWS = 24  # number of cells vertically

# World coordinates 
WORLD_MIN_X = -(GRID_COLS // 2) * CELL_SIZE  # -240
WORLD_MAX_X = (GRID_COLS // 2 - 1) * CELL_SIZE  # 220
WORLD_MIN_Y = -(GRID_ROWS // 2) * CELL_SIZE
WORLD_MAX_Y = (GRID_ROWS // 2 - 1) * CELL_SIZE

# ===== Game State =====
snake = []
direction = (CELL_SIZE, 0)  # moving right initially
food_pos = (0, 0)
game_over = False
update_interval = 120  # milliseconds between snake moves (speed)
score = 0
mode = 'simple'
initial_intervals = {'simple': 120, 'medium': 100, 'hard': 80}


# ===== Helper Functions =====
def setup_projection():
    """Defines a 2D orthographic coordinate system."""
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-250, 250, -250, 250, 0, 1)  # same style as given example
    glMatrixMode(GL_MODELVIEW)


def draw_square_center(x, y, size):
    """Draw a filled square centered at (x, y)."""
    half = size / 2
    glBegin(GL_QUADS)
    glVertex2f(x - half, y - half)
    glVertex2f(x + half, y - half)
    glVertex2f(x + half, y + half)
    glVertex2f(x - half, y + half)
    glEnd()


def draw_border():
    """Draw border rectangle around play area."""
    glLineWidth(2)
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_LINE_LOOP)
    glVertex2f(WORLD_MIN_X - CELL_SIZE / 2, WORLD_MIN_Y - CELL_SIZE / 2)
    glVertex2f(WORLD_MAX_X + CELL_SIZE / 2, WORLD_MIN_Y - CELL_SIZE / 2)
    glVertex2f(WORLD_MAX_X + CELL_SIZE / 2, WORLD_MAX_Y + CELL_SIZE / 2)
    glVertex2f(WORLD_MIN_X - CELL_SIZE / 2, WORLD_MAX_Y + CELL_SIZE / 2)
    glEnd()


def draw_text(x, y, text):
    """Draw text at position (x, y)."""
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(char))


def random_food_position():
    """Generate a random food position on the grid, not on the snake."""
    while True:
        ix = random.randint(-GRID_COLS // 2, GRID_COLS // 2 - 1)
        iy = random.randint(-GRID_ROWS // 2, GRID_ROWS // 2 - 1)
        x = ix * CELL_SIZE
        y = iy * CELL_SIZE
        if (x, y) not in snake:
            return (x, y)


def reset_game():
    """Initialize / restart the game state."""
    global snake, direction, food_pos, game_over, score, update_interval
    snake = [(0, 0), (-CELL_SIZE, 0), (-2 * CELL_SIZE, 0)]  # 3-segment snake
    direction = (CELL_SIZE, 0)  # moving right
    food_pos = random_food_position()
    game_over = False
    score = 0
    update_interval = initial_intervals[mode]


# ===== Display & Update =====
def display():
    """Main display callback for rendering each frame."""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()

    # Update window title with score and mode
    glutSetWindowTitle(f"Snake Game - Score: {score} - Mode: {mode.capitalize()}")

    # Draw background (optional)
    glClearColor(0.0, 0.0, 0.0, 1.0)

    # Draw border
    draw_border()

    # Draw food
    glColor3f(1.0, 0.0, 0.0)  # red
    draw_square_center(food_pos[0], food_pos[1], CELL_SIZE)

    # Draw snake
    for i, (x, y) in enumerate(snake):
        if i == 0:
            glColor3f(0.0, 1.0, 0.0)  # head: bright green
        else:
            glColor3f(0.0, 0.6, 0.0)  # body: darker green
        draw_square_center(x, y, CELL_SIZE)

    # If game over, draw a simple "X" in the middle (visual indication)
    if game_over:
        glLineWidth(3)
        glColor3f(1.0, 0.0, 0.0)
        glBegin(GL_LINES)
        glVertex2f(-40, -40)
        glVertex2f(40, 40)
        glVertex2f(-40, 40)
        glVertex2f(40, -40)
        glEnd()

    glutSwapBuffers()


def update(value):
    """Timer-based update: move snake and handle collisions."""
    global snake, direction, food_pos, game_over, score, update_interval

    if not game_over:
        head_x, head_y = snake[0]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        if (new_head[0] < WORLD_MIN_X or new_head[0] > WORLD_MAX_X or
                new_head[1] < WORLD_MIN_Y or new_head[1] > WORLD_MAX_Y):
            game_over = True
        # Check self collision
        elif new_head in snake:
            game_over = True
        else:
            # Move snake: add new head
            snake.insert(0, new_head)

            # Check if food eaten
            if new_head == food_pos:
                food_pos = random_food_position()
                score += 1
                # Speed up as score increases
                update_interval = max(20, initial_intervals[mode] - score * 2)
                # Don't remove tail -> snake grows
            else:
                # Remove tail -> snake keeps same length
                snake.pop()

    glutPostRedisplay()
    glutTimerFunc(update_interval, update, 0)


# ===== Input Handling =====
def special_key_listener(key, x, y):
    """Handle arrow keys for movement."""
    global direction

    # Prevent reversing directly into the opposite direction
    dx, dy = direction

    if key == GLUT_KEY_UP and dy == 0:
        direction = (0, CELL_SIZE)
    elif key == GLUT_KEY_DOWN and dy == 0:
        direction = (0, -CELL_SIZE)
    elif key == GLUT_KEY_LEFT and dx == 0:
        direction = (-CELL_SIZE, 0)
    elif key == GLUT_KEY_RIGHT and dx == 0:
        direction = (CELL_SIZE, 0)


def keyboard_listener(key, x, y):
    """Handle normal keys (e.g., restart)."""
    global game_over, mode
    if key in (b'r', b'R') or (game_over and key in (b't', b'T')):
        reset_game()
    elif key in (b'm', b'M'):
        # Cycle through modes: simple -> medium -> hard -> simple
        modes = ['simple', 'medium', 'hard']
        current_index = modes.index(mode)
        mode = modes[(current_index + 1) % len(modes)]
        reset_game()
    glutPostRedisplay()


# ===== Main Function =====
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"OpenGL Snake Game")

    reset_game()

    # Register callbacks
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)

    # Timer for game updates
    glutTimerFunc(update_interval, update, 0)

    glutMainLoop()


if __name__ == "__main__":
    main()

