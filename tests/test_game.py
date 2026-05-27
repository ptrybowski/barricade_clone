import unittest
from barricades.game import BarricadesGame

class TestBarricadesGame(unittest.TestCase):
    def test_initial_setup(self):
        game = BarricadesGame()
        self.assertEqual(game.players[0]['pos'], (4, 0))
        self.assertEqual(game.players[1]['pos'], (4, 8))
        self.assertEqual(game.current_player, 0)

    def test_basic_pawn_movement(self):
        game = BarricadesGame()
        moves = game.get_legal_pawn_moves(0)
        self.assertIn((4, 1), moves)
        self.assertIn((3, 0), moves)
        self.assertIn((5, 0), moves)
        self.assertNotIn((4, -1), moves)

    def test_straight_jump(self):
        game = BarricadesGame()
        game.players[0]['pos'] = (4, 4)
        game.players[1]['pos'] = (4, 5)
        moves = game.get_legal_pawn_moves(0)
        self.assertIn((4, 6), moves)  # Straight jump over (4, 5)

    def test_diagonal_jump_due_to_edge(self):
        game = BarricadesGame()
        game.players[0]['pos'] = (4, 7)
        game.players[1]['pos'] = (4, 8)
        moves = game.get_legal_pawn_moves(0)
        self.assertIn((3, 8), moves)
        self.assertIn((5, 8), moves)
        self.assertNotIn((4, 9), moves)

    def test_diagonal_jump_due_to_wall(self):
        game = BarricadesGame()
        game.players[0]['pos'] = (4, 4)
        game.players[1]['pos'] = (4, 5)
        # Place horizontal wall at (4, 5) blocks (4, 5)-(4, 6) and (5, 5)-(5, 6)
        # Note: h_walls[(x, y)] blocks (x, y)-(x, y+1) and (x+1, y)-(x+1, y+1)
        game.h_walls.add((4, 5))
        moves = game.get_legal_pawn_moves(0)
        self.assertIn((3, 5), moves)
        self.assertIn((5, 5), moves)
        self.assertNotIn((4, 6), moves)

    def test_wall_blocking(self):
        game = BarricadesGame()
        # Place wall between (4,0) and (4,1)
        # h_walls[(4, 0)] blocks (4,0)-(4,1) and (5,0)-(5,1)
        game.h_walls.add((4, 0))
        moves = game.get_legal_pawn_moves(0)
        self.assertNotIn((4, 1), moves)
        self.assertIn((3, 0), moves)

    def test_anti_boxing(self):
        game = BarricadesGame()
        # Try to box player 1
        # Player 1 is at (4, 8), goal is y=0
        for x in range(8):
            game.h_walls.add((x, 7))
        # Now player 1 is trapped above y=7
        self.assertFalse(game.has_path(1))

        # Test the legal wall check
        game = BarricadesGame()
        for x in range(7):
            game.h_walls.add((x, 7))
        # Last wall to box should be illegal
        self.assertFalse(game.is_legal_wall(0, 'h', 7, 7))

if __name__ == '__main__':
    unittest.main()
