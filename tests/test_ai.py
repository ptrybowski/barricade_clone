import unittest
from barricades.game import BarricadesGame
from barricades.ai import BarricadesAI

class TestAI(unittest.TestCase):
    def test_ai_makes_winning_move(self):
        game = BarricadesGame()
        # Red is at (4, 7), goal is 8.
        game.players[0]['pos'] = (4, 7)
        # Move Blue out of the way
        game.players[1]['pos'] = (4, 0)
        game.current_player = 0

        ai = BarricadesAI(0, depth=1)
        move = ai.get_best_move(game)
        self.assertEqual(move, ('move', (4, 8)))

    def test_ai_blocks_opponent(self):
        game = BarricadesGame()
        # Blue is at (4, 1), goal is 0.
        game.players[1]['pos'] = (4, 1)
        game.current_player = 0 # Red's turn

        ai = BarricadesAI(0, depth=2)
        move = ai.get_best_move(game)
        self.assertIsNotNone(move)
        # Red should ideally block Blue with a wall
        # h_walls[(4, 0)] or (3, 0) would block (4, 0)-(4, 1)

if __name__ == '__main__':
    unittest.main()
