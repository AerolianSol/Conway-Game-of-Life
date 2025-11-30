from enum import Enum
from collections import Counter

class CellState(Enum):
    DEAD = 0
    ALIVE = 1

def next_state(current_state, number_of_live_neighbors):
    return CellState.ALIVE if number_of_live_neighbors == 3 or (current_state == CellState.ALIVE and number_of_live_neighbors == 2) else CellState.DEAD

def generate_signals_for_a_cell(cell):
    y,x = cell
    return [
        (y - 1, x - 1), (y - 1, x), (y - 1, x + 1),
        (y, x - 1),                 (y, x + 1),
        (y + 1, x - 1), (y + 1, x), (y + 1, x + 1)
    ]

def generate_signals_for_multiple_cells(cells):
    return sum((generate_signals_for_a_cell(cell) for cell in cells), [])

def count_signals(signals):
    return Counter(signals)

def next_generation(live_cells):
    signals_count = count_signals(generate_signals_for_multiple_cells(live_cells))

    def becomes_alive(cell, number_of_live_neighbors):
        return next_state(CellState.ALIVE if cell in live_cells else CellState.DEAD, number_of_live_neighbors) == CellState.ALIVE

    return set([cell for cell, number_of_live_neighbors in signals_count.items() if becomes_alive(cell, number_of_live_neighbors)])

def get_bounds(points):
    if not points:
        return ((0, 0), (10, 10))
    minY = min(points)[0] - 10
    maxY = max(points)[0] + 10
    minX = min(points, key = lambda t: t[1])[1] - 10
    maxX = max(points, key = lambda t: t[1])[1] + 10
    return ((minY, minX), (maxY, maxX)) 
