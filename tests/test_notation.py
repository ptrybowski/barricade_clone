import unittest
from barricades.game import BarricadesGame
from barricades.notation import game_to_notation, notation_to_game, visualize_board

class TestNotation(unittest.TestCase):
    def test_notation_conversion(self):
        game = BarricadesGame()
        game.players[0]['pos'] = (2, 4) # c5
        game.players[1]['pos'] = (2, 5) # c6
        game.h_walls.add((0, 0)) # ha1
        game.v_walls.add((4, 6)) # ve7

        notation = game_to_notation(game)
        # Expectation: Rc5Bc6ha1ve7 (or similar order for walls)
        self.assertIn("Rc5", notation)
        self.assertIn("Bc6", notation)
        self.assertIn("ha1", notation)
        self.assertIn("ve7", notation)

        # Test back conversion
        game2 = notation_to_game(notation)
        self.assertEqual(game2.players[0]['pos'], (2, 4))
        self.assertEqual(game2.players[1]['pos'], (2, 5))
        self.assertIn((0, 0), game2.h_walls)
        self.assertIn((4, 6), game2.v_walls)

    def test_visualization(self):
        game = BarricadesGame()
        board_str = visualize_board(game)
        print("\nInitial Board:")
        print(board_str)
        self.assertIn("R", board_str)
        self.assertIn("B", board_str)

if __name__ == '__main__':
    unittest.main()
