"""
Block Game - A falling blocks game with difficulty levels and scoring
"""
from game import Game
from renderer import Renderer


def main():
    """Main game loop"""
    # Initialize renderer first to show difficulty menu
    renderer = Renderer()
    
    # Get difficulty from GUI menu
    difficulty = renderer.show_difficulty_menu()
    
    # Initialize game
    game = Game(difficulty=difficulty)
    
    running = True
    
    try:
        while running:
            # Get frame time
            dt = renderer.get_fps()
            
            # Handle user input
            actions = renderer.handle_events()
            
            if actions['quit']:
                running = False
            elif actions['restart']:
                game = Game(difficulty=difficulty)
            else:
                if actions['move_left']:
                    game.move_block(-1)
                if actions['move_right']:
                    game.move_block(1)
                if actions['drop']:
                    game.hard_drop()
            
            # Update game state
            game.update(dt)
            
            # Render
            renderer.render(game)
            
            # Frame timing
            renderer.tick()
    
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")
    finally:
        renderer.quit()
        print("Game ended. Final Score:", game.score)
        print("Lines Cleared:", game.lines_cleared)


if __name__ == "__main__":
    main()
