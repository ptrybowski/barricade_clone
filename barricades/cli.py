import sys
from barricades.game import BarricadesGame
from barricades.notation import visualize_board, game_to_notation, notation_to_game, pos_to_notation, notation_to_pos
from barricades.ai import BarricadesAI

def parse_move(move_str, game):
    # Example: e2 (move pawn to e2)
    # Example: h-a1 (horizontal wall at a1)
    # Example: v-e7 (vertical wall at e7)
    if '-' in move_str:
        wall_type, pos_str = move_str.split('-')
        if wall_type not in ['h', 'v']:
            return None
        try:
            pos = notation_to_pos(pos_str)
            return ('wall', wall_type, pos[0], pos[1])
        except:
            return None
    else:
        try:
            pos = notation_to_pos(move_str)
            return ('move', pos)
        except:
            return None

def main():
    print("Welcome to Barricades!")
    print("Players: Red (R) starts at e1, goal is row 9.")
    print("         Blue (B) starts at e9, goal is row 1.")

    mode = input("Select mode: 1. Human vs AI, 2. AI vs AI, 3. Human vs Human [1]: ") or "1"

    game = BarricadesGame()

    init_notat = input("Initial notation (press enter for default): ")
    if init_notat:
        try:
            game = notation_to_game(init_notat)
        except:
            print("Invalid notation, using default.")
            game = BarricadesGame()

    ai_red = None
    ai_blue = None

    if mode == "1":
        ai_blue = BarricadesAI(1, depth=2)
    elif mode == "2":
        ai_red = BarricadesAI(0, depth=2)
        ai_blue = BarricadesAI(1, depth=2)

    while game.winner is None:
        print("\n" + visualize_board(game))
        print(f"Current state: {game_to_notation(game)}")
        print(f"Player {'Red' if game.current_player == 0 else 'Blue'}'s turn.")
        print(f"Walls left: Red: {game.players[0]['walls']}, Blue: {game.players[1]['walls']}")

        legal_moves = game.get_legal_moves()

        move = None
        if (game.current_player == 0 and ai_red) or (game.current_player == 1 and ai_blue):
            print("AI is thinking...")
            ai = ai_red if game.current_player == 0 else ai_blue
            move = ai.get_best_move(game)
            if move[0] == 'move':
                print(f"AI moves pawn to {pos_to_notation(move[1])}")
            else:
                print(f"AI places {move[1]} wall at {pos_to_notation((move[2], move[3]))}")
        else:
            while True:
                move_str = input("Enter move (e.g., 'e2' or 'h-a1'): ")
                move = parse_move(move_str, game)
                if move in legal_moves:
                    break
                else:
                    print("Illegal move! Try again.")
                    print(f"Available pawn moves: {[pos_to_notation(m[1]) for m in legal_moves if m[0] == 'move']}")

        game.make_move(move)

    print("\n" + visualize_board(game))
    print(f"Game Over! {'Red' if game.winner == 0 else 'Blue'} wins!")

if __name__ == "__main__":
    main()
