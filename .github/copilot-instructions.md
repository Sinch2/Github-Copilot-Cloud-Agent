# Block Game - AI Coding Agent Instructions

## Architecture Overview

This is a Python Tetris-like falling blocks game with difficulty progression. The architecture separates concerns into four core modules:

- **[config.py](../config.py)**: Configuration constants, block shapes, and difficulty settings
- **[game.py](../game.py)**: Game state logic, block physics, collision detection, and scoring
- **[renderer.py](../renderer.py)**: Pygame-based rendering and input handling
- **[main.py](../main.py)**: Game loop orchestration and difficulty selection menu

## Key Design Patterns

### Difficulty-Driven Configuration
Difficulty ('easy', 'medium', 'hard') controls block shapes, fall speed, and scoring:
```python
# config.py: DIFFICULTY_SETTINGS dict maps difficulty → shapes, fall_speed, line_points
# game.py: Game.__init__() retrieves settings via self.settings = DIFFICULTY_SETTINGS[difficulty]
```
**When adding features**: Always check `DIFFICULTY_SETTINGS` to make features difficulty-aware (e.g., new input mechanics should scale with fall_speed).

### Block Validation Pattern
Block movement is validated before committing via `is_valid(board)`, which checks boundaries and collisions. Failed moves are reverted:
```python
# game.py: move_block() moves, validates, then reverts if invalid
```
**When modifying block behavior**: Always preserve the move-validate-revert pattern to prevent invalid board states.

### Score Multiplier System
Multi-line clears apply combos: clearing 4 lines = 6x multiplier (COMBO_MULTIPLIER[4]).
```python
# config.py: COMBO_MULTIPLIER = {1: 1.0, 2: 2.5, 3: 4.0, 4: 6.0}
# game.py: clear_lines() multiplies points by num_lines combo
```

### Game Loop Timing
Frame timing uses elapsed delta-time (`dt`) passed to `game.update(dt)`:
```python
# main.py: dt = renderer.get_fps() (converts ms to seconds)
# game.py: fall_time accumulates; resets when >= 1.0/fall_speed
```
**Critical for physics**: Always convert timings to seconds; avoid hardcoded frame counts.

## Board State Representation

- **0** = empty cell
- **1** = locked/filled cell
- **2** = active falling block (only in get_board() copy, not actual board)

The board is a 30×30 grid (GRID_HEIGHT × GRID_WIDTH). Blocks store relative shape coordinates; absolute positions computed via `Block.get_cells()`.

## Critical Workflows

### Starting the Game
```bash
# Run: activates difficulty menu → Game + Renderer initialization → main loop
python main.py
```

### Game Loop (main.py ~55-82)
1. Get frame delta-time
2. Handle input (move left/right, drop, quit, restart)
3. Call `game.update(dt)` → triggers gravity and line clearing
4. Call `renderer.render(game)` → displays board + UI
5. Call `renderer.tick()` → caps FPS to 60

### Adding New Features
- **UI changes**: Modify `renderer.draw_ui()` or add new draw methods
- **Game logic changes**: Add methods to `Game` class, use same timing pattern
- **Input handling**: Add new action key to `renderer.handle_events()` and wire in main loop
- **Scoring changes**: Modify `clear_lines()` or `place_block()`

## Common Pitfalls

1. **Forgetting diff-based settings**: New game mechanics must check `self.settings` (e.g., max speed for hard mode)
2. **Hardcoding time**: Always use `dt` from renderer; never assume 60 FPS for timing logic
3. **Mutating shared board**: Always use `get_board()` copy for rendering; never modify during render
4. **Block shape representation**: Shapes are relative (row, col) offsets; `get_cells()` computes absolute positions

## External Dependencies

- **pygame**: Window, input, rendering. Initialized in `Renderer.__init__()`.
- **random**: Block selection in `Game.spawn_block()`
- **time**: Elapsed time tracking for UI timer

No external data files or APIs required.

## Testing Entry Points

- **Game logic**: Call `Game(difficulty='hard')` then `game.update(dt)` and inspect `game.board`
- **Renderer**: Instantiate `Renderer`, call `renderer.render(game)`
- **Input**: Call `renderer.handle_events()` and verify action dict keys
- **Scoring**: Place blocks via `game.place_block()`, verify `game.score` and `game.lines_cleared`
