import random
import time
from config import GRID_WIDTH, GRID_HEIGHT, DIFFICULTY_SETTINGS, COMBO_MULTIPLIER


class Block:
    """Represents a falling block/piece"""
    def __init__(self, shape, x, y, color=(100, 200, 255)):
        self.shape = shape  # List of (row, col) offsets
        self.x = x          # Column position
        self.y = y          # Row position
        self.color = color
        self.rotation_index = 0

    def get_cells(self):
        """Return absolute positions of block cells"""
        cells = []
        for row, col in self.shape:
            cells.append((self.y + row, self.x + col))
        return cells

    def move_left(self):
        self.x -= 1

    def move_right(self):
        self.x += 1

    def move_down(self):
        self.y += 1

    def hard_drop(self):
        """Move block to the bottom instantly"""
        while True:
            self.y += 1
            if not self.is_valid():
                self.y -= 1
                break

    def is_valid(self, board=None):
        """Check if block position is valid"""
        for row, col in self.shape:
            abs_row = self.y + row
            abs_col = self.x + col
            
            # Check boundaries
            if abs_col < 0 or abs_col >= GRID_WIDTH or abs_row < 0 or abs_row >= GRID_HEIGHT:
                return False
            
            # Check collision with board
            if board and abs_row >= 0 and board[abs_row][abs_col] != 0:
                return False
        
        return True


class Game:
    """Main game logic"""
    def __init__(self, difficulty='easy'):
        self.difficulty = difficulty
        self.settings = DIFFICULTY_SETTINGS[difficulty]
        
        # Board: 0 = empty, 1 = filled
        self.board = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        
        # Game state
        self.score = 0
        self.lines_cleared = 0
        self.game_over = False
        self.elapsed_time = 0.0
        self.current_block = None
        self.next_block = None
        
        # Timing
        self.fall_time = 0.0
        self.spawn_time = 0.0
        self.start_time = time.time()
        
        # Initialize first blocks
        self.spawn_block()
        self.spawn_block()

    def spawn_block(self):
        """Spawn a new block"""
        if self.current_block is not None:
            self.next_block = self.current_block
        
        # Select random shape based on difficulty
        shapes_dict = self.settings['shapes']
        shape_type = random.choice(list(shapes_dict.keys()))
        shape = random.choice(shapes_dict[shape_type])
        
        # Spawn at top center
        self.current_block = Block(shape, GRID_WIDTH // 2 - 1, 0)
        
        # Check game over condition
        if not self.current_block.is_valid(self.board):
            self.game_over = True

    def move_block(self, direction):
        """Move current block left (-1) or right (1)"""
        if self.game_over or self.current_block is None:
            return
        
        if direction == -1:
            self.current_block.move_left()
        else:
            self.current_block.move_right()
        
        if not self.current_block.is_valid(self.board):
            if direction == -1:
                self.current_block.move_right()
            else:
                self.current_block.move_left()

    def hard_drop(self):
        """Instantly drop block to bottom"""
        if self.game_over or self.current_block is None:
            return
        
        self.current_block.hard_drop()
        self.place_block()

    def place_block(self):
        """Lock current block to board and spawn new one"""
        if self.current_block is None:
            return
        
        for row, col in self.current_block.get_cells():
            if 0 <= row < GRID_HEIGHT and 0 <= col < GRID_WIDTH:
                self.board[row][col] = 1
        
        # Clear complete lines
        self.clear_lines()
        
        # Spawn next block
        self.spawn_block()

    def clear_lines(self):
        """Check for and clear complete lines"""
        lines_to_clear = []
        
        for row in range(GRID_HEIGHT):
            if all(self.board[row]):
                lines_to_clear.append(row)
        
        if lines_to_clear:
            # Remove complete lines
            for row in reversed(lines_to_clear):
                del self.board[row]
                self.board.insert(0, [0] * GRID_WIDTH)
            
            # Calculate score with combo multiplier
            num_lines = len(lines_to_clear)
            multiplier = COMBO_MULTIPLIER.get(num_lines, COMBO_MULTIPLIER[4])
            points = self.settings['line_points'] * multiplier
            
            self.score += int(points)
            self.lines_cleared += num_lines

    def update(self, dt):
        """Update game state"""
        if self.game_over:
            return
        
        self.elapsed_time = time.time() - self.start_time
        self.fall_time += dt
        
        # Gravity: drop block periodically
        fall_threshold = 1.0 / self.settings['fall_speed']
        if self.fall_time >= fall_threshold:
            self.fall_time = 0.0
            if self.current_block:
                self.current_block.move_down()
                
                # Check collision
                if not self.current_block.is_valid(self.board):
                    self.current_block.move_down.__name__ = 'move_up'  # Mark for undo
                    self.current_block.y -= 1
                    self.place_block()

    def get_board(self):
        """Get current board state (with current block rendered)"""
        board_copy = [row[:] for row in self.board]
        
        if self.current_block:
            for row, col in self.current_block.get_cells():
                if 0 <= row < GRID_HEIGHT and 0 <= col < GRID_WIDTH:
                    board_copy[row][col] = 2  # 2 = active block
        
        return board_copy
