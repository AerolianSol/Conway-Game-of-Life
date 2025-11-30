import unittest

from parameterized import parameterized
from src.game_of_life import CellState, next_state, generate_signals_for_a_cell, generate_signals_for_multiple_cells, count_signals, next_generation, get_bounds

class GameOfLifeTests(unittest.TestCase):
  def test_canary(self):
    self.assertTrue(True)

  @parameterized.expand([
    (0, CellState.DEAD),
    (1, CellState.DEAD),
    (2, CellState.DEAD),
    (5, CellState.DEAD),
    (8, CellState.DEAD),
    (3, CellState.ALIVE)
  ])
  def test_dead_cell_behavior(self, live_neighbors, expected):
    self.assertEqual(next_state(CellState.DEAD, live_neighbors), expected)

  @parameterized.expand([
    (1, CellState.DEAD),
    (4, CellState.DEAD),
    (8, CellState.DEAD),
    (2, CellState.ALIVE),
    (3, CellState.ALIVE)
  ])
  def test_live_cell_behavior(self, live_neighbors, expected):
    self.assertEqual(next_state(CellState.ALIVE, live_neighbors), expected)

  @parameterized.expand([
    ((2, 3), [(1, 2), (1, 3), (1, 4), (2, 2), (2, 4), (3, 2), (3, 3), (3, 4)]),
    ((3, 3), [(2, 2), (2, 3), (2, 4), (3, 2), (3, 4), (4, 2), (4, 3), (4, 4)]),
    ((2, 4), [(1, 3), (1, 4), (1, 5), (2, 3), (2, 5), (3, 3), (3, 4), (3, 5)]),
    ((0, 0), [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)])
  ])
  def test_signal_detection(self, cell, expected):
    self.assertEqual(generate_signals_for_a_cell(cell), expected)

  @parameterized.expand([
    ([], []),
    ([(2, 3)], [(1, 2), (1, 3), (1, 4), (2, 2), (2, 4), (3, 2), (3, 3), (3, 4)]),
    ([(2, 3) ,(3, 3)], [(1, 2), (1, 3), (1, 4), (2, 2), (2, 4), (3, 2), (3, 3), (3, 4), (2, 2), (2, 3), (2, 4), (3, 2), (3, 4), (4, 2), (4, 3), (4, 4)]),
    ([(3, 3), (2, 4), (0, 0)], [(2, 2), (2, 3), (2, 4), (3, 2), (3, 4), (4, 2), (4, 3), (4, 4), (1, 3), (1, 4), (1, 5), (2, 3), (2, 5), (3, 3), (3, 4), (3, 5), (-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)])
  ])
  def test_signals_for_position(self, cells, expected):
    self.assertEqual(generate_signals_for_multiple_cells(cells), expected)

  @parameterized.expand([
    ([], {}),
    ([(2, 3)], {(2, 3): 1}),
    ([(2, 3), (3, 3)], {(2, 3): 1, (3, 3): 1}),
    ([(2, 3), (3, 3), (2, 3)], {(2, 3): 2, (3, 3): 1})
  ])
  def test_count_based_off_signals(self, signals, expected):
    self.assertEqual(count_signals(signals), expected)

  def test_no_cells_empty_generation(self):
    self.assertEqual(next_generation(set()), set())

  def test_one_cells_empty_generation(self):
    self.assertEqual(next_generation(set([(0, 0)])), set())

  def test_two_cells_next_to_another_empty_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (0, 1)])), set())

  def test_three_cells_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (2, 0), (1, 1)])), set([(1, 0), (1, 1)]))

  def test_block_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (0, 1), (1, 0), (1, 1)])), set([(0, 0), (1, 0), (0, 1), (1, 1)]))

  def test_beehive_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (0, 1), (1, 2), (2, 1), (2, 0), (1, -1)])), set([(0, 0), (0, 1), (1, 2), (2, 1), (2, 0), (1, -1)]))

  def test_horizontal_blinker_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (0, 1), (0, -1)])), set([(0, 0), (1, 0), (-1, 0)]))

  def test_vertcal_blinker_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (1, 0), (-1, 0)])), set([(0, 0), (0, 1), (0, -1)]))

  def test_glider_top_live_next_generation(self):
    self.assertEqual(next_generation(set([(0, 0), (1, 1), (1, 2), (2, 1), (2, 0)])), set([(0, 1), (1, 2), (2, 2), (2, 1), (2, 0)]))

  @parameterized.expand([
    ([], ((0, 0), (10, 10))),
    ([(-10, 10)], ((-20, 0), (0, 20))),
    ([(5, 2), (0, 6)], ((-10, -8), (15, 16))),
    ([(0, 0), (0, 0), (0, 0)], ((-10, -10), (10, 10))),
    ([(-5, 5), (3, 2), (10, 8), (4, 5)], ((-15, -8), (20, 18)))
  ])
  def test_bounds(self, points, expected):
    self.assertEqual(get_bounds(points), expected)

if __name__ == '__main__': 
  unittest.main()
