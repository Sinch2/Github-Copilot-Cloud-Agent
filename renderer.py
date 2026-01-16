import pygame
import sys
from config import (
    GRID_WIDTH, GRID_HEIGHT, CELL_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    COLOR_BACKGROUND, COLOR_GRID, COLOR_TEXT, COLOR_BLOCK, COLOR_BLOCK_FILLED
)


class Renderer:
    """Handles all game rendering with pygame"""
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Block Game")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 32)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)

    def draw_board(self, board):
        """Draw the game board"""
        # Draw grid background
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                x = col * CELL_SIZE
                y = row * CELL_SIZE
                rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                
                # Draw grid lines
                pygame.draw.rect(self.screen, COLOR_GRID, rect, 1)
                
                # Draw filled cells
                if board[row][col] == 1:
                    pygame.draw.rect(self.screen, COLOR_BLOCK_FILLED, rect)
                elif board[row][col] == 2:  # Active block
                    pygame.draw.rect(self.screen, COLOR_BLOCK, rect)

    def draw_ui(self, score, lines_cleared, elapsed_time, difficulty, game_over):
        """Draw UI elements (score, timer, difficulty)"""
        ui_x = GRID_WIDTH * CELL_SIZE + 10
        
        # Title
        title = self.font_large.render("BLOCK GAME", True, COLOR_TEXT)
        self.screen.blit(title, (ui_x, 20))
        
        # Score
        score_text = self.font_medium.render(f"Score: {score}", True, COLOR_TEXT)
        self.screen.blit(score_text, (ui_x, 70))
        
        # Lines cleared
        lines_text = self.font_medium.render(f"Lines: {lines_cleared}", True, COLOR_TEXT)
        self.screen.blit(lines_text, (ui_x, 110))
        
        # Difficulty
        difficulty_text = self.font_medium.render(f"Difficulty:", True, COLOR_TEXT)
        self.screen.blit(difficulty_text, (ui_x, 150))
        diff_color = (100, 255, 100) if difficulty == 'easy' else (255, 200, 0) if difficulty == 'medium' else (255, 100, 100)
        diff_name = self.font_medium.render(difficulty.upper(), True, diff_color)
        self.screen.blit(diff_name, (ui_x, 180))
        
        # Timer
        minutes = int(elapsed_time) // 60
        seconds = int(elapsed_time) % 60
        timer_text = self.font_medium.render(f"Time: {minutes:02d}:{seconds:02d}", True, COLOR_TEXT)
        self.screen.blit(timer_text, (ui_x, 230))
        
        # Game Over message
        if game_over:
            game_over_text = self.font_large.render("GAME OVER", True, (255, 0, 0))
            self.screen.blit(game_over_text, (ui_x, 300))
            restart_text = self.font_small.render("Press R to Restart", True, COLOR_TEXT)
            self.screen.blit(restart_text, (ui_x, 340))

    def draw_controls(self):
        """Draw control instructions"""
        ui_x = GRID_WIDTH * CELL_SIZE + 10
        controls_y = WINDOW_HEIGHT - 100
        
        controls = [
            "Controls:",
            "← → Move",
            "Space Drop",
            "R Restart",
        ]
        
        for i, control in enumerate(controls):
            text = self.font_small.render(control, True, COLOR_TEXT)
            self.screen.blit(text, (ui_x, controls_y + i * 25))

    def render(self, game):
        """Main render function"""
        self.screen.fill(COLOR_BACKGROUND)
        
        # Get board with current block
        board = game.get_board()
        
        # Draw game elements
        self.draw_board(board)
        self.draw_ui(game.score, game.lines_cleared, game.elapsed_time, game.difficulty, game.game_over)
        self.draw_controls()
        
        pygame.display.flip()

    def handle_events(self):
        """Handle user input and events"""
        actions = {
            'quit': False,
            'move_left': False,
            'move_right': False,
            'drop': False,
            'restart': False,
        }
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                actions['quit'] = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    actions['move_left'] = True
                elif event.key == pygame.K_RIGHT:
                    actions['move_right'] = True
                elif event.key == pygame.K_SPACE:
                    actions['drop'] = True
                elif event.key == pygame.K_r:
                    actions['restart'] = True
        
        return actions

    def get_fps(self):
        """Get current FPS for timing"""
        return self.clock.get_time() / 1000.0  # Convert to seconds

    def tick(self):
        """Update clock"""
        self.clock.tick(FPS)

    def show_difficulty_menu(self):
        """Display difficulty selection menu in a GUI window"""
        selected_difficulty = None
        menu_running = True
        
        # Menu button positions
        button_width = 200
        button_height = 60
        button_spacing = 80
        start_x = (WINDOW_WIDTH - button_width) // 2
        start_y = WINDOW_HEIGHT // 2 - 100
        
        buttons = [
            {'name': 'Easy', 'value': 'easy', 'rect': pygame.Rect(start_x, start_y, button_width, button_height), 'color': (100, 255, 100)},
            {'name': 'Medium', 'value': 'medium', 'rect': pygame.Rect(start_x, start_y + button_spacing, button_width, button_height), 'color': (255, 200, 100)},
            {'name': 'Hard', 'value': 'hard', 'rect': pygame.Rect(start_x, start_y + button_spacing * 2, button_width, button_height), 'color': (255, 100, 100)},
        ]
        
        while menu_running:
            self.screen.fill(COLOR_BACKGROUND)
            
            # Draw title
            title = self.font_large.render("BLOCK GAME", True, COLOR_TEXT)
            title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 50))
            self.screen.blit(title, title_rect)
            
            subtitle = self.font_medium.render("Select Difficulty", True, COLOR_TEXT)
            subtitle_rect = subtitle.get_rect(center=(WINDOW_WIDTH // 2, 120))
            self.screen.blit(subtitle, subtitle_rect)
            
            # Draw buttons
            mouse_pos = pygame.mouse.get_pos()
            for button in buttons:
                # Highlight button on hover
                is_hovered = button['rect'].collidepoint(mouse_pos)
                button_color = tuple(min(c + 50, 255) for c in button['color']) if is_hovered else button['color']
                
                pygame.draw.rect(self.screen, button_color, button['rect'])
                pygame.draw.rect(self.screen, COLOR_TEXT, button['rect'], 3)
                
                button_text = self.font_medium.render(button['name'], True, (20, 20, 20))
                text_rect = button_text.get_rect(center=button['rect'].center)
                self.screen.blit(button_text, text_rect)
            
            pygame.display.flip()
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    for button in buttons:
                        if button['rect'].collidepoint(event.pos):
                            selected_difficulty = button['value']
                            menu_running = False
                elif event.type == pygame.KEYDOWN:
                    # Keyboard shortcuts: 1, 2, 3
                    if event.key == pygame.K_1:
                        selected_difficulty = 'easy'
                        menu_running = False
                    elif event.key == pygame.K_2:
                        selected_difficulty = 'medium'
                        menu_running = False
                    elif event.key == pygame.K_3:
                        selected_difficulty = 'hard'
                        menu_running = False
            
            self.clock.tick(FPS)
        
        return selected_difficulty

    def quit(self):
        """Clean up pygame"""
        pygame.quit()
