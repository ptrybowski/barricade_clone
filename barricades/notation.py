from barricades.game import BarricadesGame

def pos_to_notation(pos):
    x, y = pos
    return f"{chr(ord('a') + x)}{y + 1}"

def notation_to_pos(notat):
    x = ord(notat[0]) - ord('a')
    y = int(notat[1:]) - 1
    return (x, y)

def game_to_notation(game):
    res = []
    res.append(f"R{pos_to_notation(game.players[0]['pos'])}")
    res.append(f"B{pos_to_notation(game.players[1]['pos'])}")

    # Sort walls to make notation deterministic
    for x, y in sorted(list(game.h_walls)):
        res.append(f"h{pos_to_notation((x, y))}")
    for x, y in sorted(list(game.v_walls)):
        res.append(f"v{pos_to_notation((x, y))}")

    return "".join(res)

def notation_to_game(notation):
    game = BarricadesGame()
    # Reset players and walls
    game.h_walls = set()
    game.v_walls = set()

    i = 0
    while i < len(notation):
        char = notation[i]
        if char == 'R':
            pos_str = notation[i+1:i+3]
            game.players[0]['pos'] = notation_to_pos(pos_str)
            i += 3
        elif char == 'B':
            pos_str = notation[i+1:i+3]
            game.players[1]['pos'] = notation_to_pos(pos_str)
            i += 3
        elif char == 'h':
            pos_str = notation[i+1:i+3]
            game.h_walls.add(notation_to_pos(pos_str))
            i += 3
        elif char == 'v':
            pos_str = notation[i+1:i+3]
            game.v_walls.add(notation_to_pos(pos_str))
            i += 3
        else:
            i += 1

    # Recalculate wall counts based on notation
    # (Assuming notation only contains currently placed walls)
    # This is a bit tricky since we don't know who placed which wall.
    # For now, let's just use it for state description as requested.
    return game

def visualize_board(game):
    # Board size 9x9
    # We need to represent cells and gaps for walls.
    # Each cell is 3x1 spaces.
    # +---+---+---+
    # | R |   | B |
    # +---+---+---+

    lines = []
    for y in range(8, -1, -1):
        # Cell row
        cell_line = ""
        for x in range(9):
            if game.players[0]['pos'] == (x, y):
                cell_line += " R "
            elif game.players[1]['pos'] == (x, y):
                cell_line += " B "
            else:
                cell_line += " . "

            # Vertical wall gap
            if x < 8:
                if (x, y) in game.v_walls or (x, y - 1) in game.v_walls:
                    cell_line += "|"
                else:
                    cell_line += " "
        lines.append(cell_line)

        # Horizontal wall row
        if y > 0:
            wall_line = ""
            for x in range(9):
                if (x, y - 1) in game.h_walls or (x - 1, y - 1) in game.h_walls:
                    wall_line += "---"
                else:
                    wall_line += "   "

                # Intersection
                if x < 8:
                    wall_line += "+"
            lines.append(wall_line)

    # Add coordinate labels
    header = "  a   b   c   d   e   f   g   h   i"
    # Actually let's just return the multiline string

    output = []
    for i, line in enumerate(lines):
        if i % 2 == 0:
            row_num = 9 - (i // 2)
            output.append(f"{row_num} {line}")
        else:
            output.append(f"  {line}")
    output.append("  " + header[2:])
    return "\n".join(output)
