# Game Configuration and Constants

# Grid Settings
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 20

# Display Settings
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE + 200
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE
FPS = 60

# Colors
COLOR_BACKGROUND = (20, 20, 20)
COLOR_GRID = (40, 40, 40)
COLOR_TEXT = (255, 255, 255)
COLOR_BLOCK = (100, 200, 255)
COLOR_BLOCK_FILLED = (0, 150, 255)

# Block Types and Shapes based on Difficulty
# Easy: Rectangles only
SHAPES_EASY = {
    'rectangle': [
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # 2x2 square
        [(0, 0), (0, 1), (0, 2)],           # 1x3 rectangle
        [(0, 0), (1, 0), (2, 0)],           # 3x1 rectangle
    ]
}

# Medium: Rectangles + L-shapes
SHAPES_MEDIUM = {
    'rectangle': [
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # 2x2 square
        [(0, 0), (0, 1), (0, 2)],           # 1x3 rectangle
        [(0, 0), (1, 0), (2, 0)],           # 3x1 rectangle
    ],
    'l_shape': [
        [(0, 0), (1, 0), (2, 0), (2, 1)],  # L rotations
        [(0, 0), (0, 1), (0, 2), (1, 0)],
        [(0, 0), (0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 0), (1, 1), (1, 2)],
    ]
}

# Hard: All Tetris pieces (I, O, T, S, Z, J, L)
SHAPES_HARD = {
    'I': [[(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 0), (0, 1), (0, 2), (0, 3)]],
    'O': [[(0, 0), (0, 1), (1, 0), (1, 1)]],
    'T': [[(0, 1), (1, 0), (1, 1), (1, 2)], [(0, 0), (1, 0), (1, 1), (2, 0)],
          [(1, 0), (0, 1), (1, 1), (2, 1)], [(0, 2), (1, 1), (1, 2), (2, 2)]],
    'S': [[(0, 1), (0, 2), (1, 0), (1, 1)], [(0, 0), (1, 0), (1, 1), (2, 1)]],
    'Z': [[(0, 0), (0, 1), (1, 1), (1, 2)], [(0, 1), (1, 0), (1, 1), (2, 0)]],
    'J': [[(0, 0), (1, 0), (2, 0), (2, 1)], [(0, 0), (0, 1), (1, 1), (2, 1)],
          [(0, 0), (0, 1), (1, 0), (2, 0)], [(0, 0), (1, 0), (2, 0), (2, 1)]],
    'L': [[(0, 0), (0, 1), (0, 2), (1, 0)], [(0, 0), (1, 0), (2, 0), (0, 1)],
          [(0, 2), (1, 0), (1, 1), (1, 2)], [(0, 0), (0, 1), (1, 1), (2, 1)]],
}

# Difficulty Settings
DIFFICULTY_SETTINGS = {
    'easy': {
        'shapes': SHAPES_EASY,
        'fall_speed': 0.5,      # blocks per second
        'spawn_interval': 1.0,   # seconds between spawns
        'line_points': 100,
    },
    'medium': {
        'shapes': SHAPES_MEDIUM,
        'fall_speed': 1.0,
        'spawn_interval': 0.8,
        'line_points': 200,
    },
    'hard': {
        'shapes': SHAPES_HARD,
        'fall_speed': 2.0,
        'spawn_interval': 0.6,
        'line_points': 300,
    }
}

# Scoring
COMBO_MULTIPLIER = {
    1: 1.0,
    2: 2.5,
    3: 4.0,
    4: 6.0,
}
