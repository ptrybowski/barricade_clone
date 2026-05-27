import collections
import copy

class BarricadesGame:
    def __init__(self):
        self.board_size = 9
        # Player 0: Red, Player 1: Blue
        # Red starts at middle of bottom row (e1) -> (4, 0)
        # Blue starts at middle of top row (e9) -> (4, 8)
        self.players = [
            {'pos': (4, 0), 'goal_y': 8, 'walls': 10},
            {'pos': (4, 8), 'goal_y': 0, 'walls': 10}
        ]
        self.h_walls = set()  # (x, y) blocks (x, y)-(x, y+1) and (x+1, y)-(x+1, y+1)
        self.v_walls = set()  # (x, y) blocks (x, y)-(x+1, y) and (x, y+1)-(x+1, y+1)
        self.current_player = 0
        self.winner = None

    def copy(self):
        new_game = BarricadesGame()
        new_game.players = [p.copy() for p in self.players]
        new_game.h_walls = self.h_walls.copy()
        new_game.v_walls = self.v_walls.copy()
        new_game.current_player = self.current_player
        new_game.winner = self.winner
        return new_game

    def is_wall_between(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        if x1 == x2:  # Vertical move
            y_min = min(y1, y2)
            # A horizontal wall at (x, y_min) blocks (x, y_min)-(x, y_min+1)
            # and (x+1, y_min)-(x+1, y_min+1)
            if (x1, y_min) in self.h_walls or (x1 - 1, y_min) in self.h_walls:
                return True
        elif y1 == y2:  # Horizontal move
            x_min = min(x1, x2)
            # A vertical wall at (x_min, y) blocks (x_min, y)-(x_min+1, y)
            # and (x_min, y+1)-(x_min+1, y+1)
            if (x_min, y1) in self.v_walls or (x_min, y1 - 1) in self.v_walls:
                return True
        return False

    def get_legal_pawn_moves(self, player_idx):
        pos = self.players[player_idx]['pos']
        opp_pos = self.players[1 - player_idx]['pos']
        x, y = pos
        moves = []

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 9 and 0 <= ny < 9:
                if (nx, ny) == opp_pos:
                    # Jumping rules
                    if not self.is_wall_between((x, y), (nx, ny)):
                        snx, sny = nx + dx, ny + dy
                        if 0 <= snx < 9 and 0 <= sny < 9 and not self.is_wall_between((nx, ny), (snx, sny)):
                            moves.append((snx, sny))
                        else:
                            # Diagonal jump if straight is blocked by edge or wall
                            if dx == 0:  # Vertical jump blocked
                                for ddx in [-1, 1]:
                                    dnx, dny = nx + ddx, ny
                                    if 0 <= dnx < 9 and 0 <= dny < 9:
                                        if not self.is_wall_between((nx, ny), (dnx, dny)):
                                            moves.append((dnx, dny))
                            else:  # Horizontal jump blocked
                                for ddy in [-1, 1]:
                                    dnx, dny = nx, ny + ddy
                                    if 0 <= dnx < 9 and 0 <= dny < 9:
                                        if not self.is_wall_between((nx, ny), (dnx, dny)):
                                            moves.append((dnx, dny))
                else:
                    if not self.is_wall_between((x, y), (nx, ny)):
                        moves.append((nx, ny))
        return list(set(moves))

    def is_legal_wall(self, player_idx, wall_type, x, y):
        if self.players[player_idx]['walls'] <= 0:
            return False
        if x < 0 or x >= 8 or y < 0 or y >= 8:
            return False

        if wall_type == 'h':
            if (x, y) in self.h_walls: return False
            if (x - 1, y) in self.h_walls: return False
            if (x + 1, y) in self.h_walls: return False
            if (x, y) in self.v_walls: return False
        else:  # 'v'
            if (x, y) in self.v_walls: return False
            if (x, y - 1) in self.v_walls: return False
            if (x, y + 1) in self.v_walls: return False
            if (x, y) in self.h_walls: return False

        # Anti-boxing rule
        if wall_type == 'h':
            self.h_walls.add((x, y))
        else:
            self.v_walls.add((x, y))

        possible = self.has_path(0) and self.has_path(1)

        if wall_type == 'h':
            self.h_walls.remove((x, y))
        else:
            self.v_walls.remove((x, y))

        return possible

    def has_path(self, player_idx):
        start = self.players[player_idx]['pos']
        goal_y = self.players[player_idx]['goal_y']

        queue = collections.deque([start])
        visited = {start}

        while queue:
            curr_x, curr_y = queue.popleft()
            if curr_y == goal_y:
                return True

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = curr_x + dx, curr_y + dy
                if 0 <= nx < 9 and 0 <= ny < 9 and (nx, ny) not in visited:
                    if not self.is_wall_between((curr_x, curr_y), (nx, ny)):
                        visited.add((nx, ny))
                        queue.append((nx, ny))
        return False

    def get_legal_moves(self):
        if self.winner is not None:
            return []

        moves = []
        # Pawn moves
        for pos in self.get_legal_pawn_moves(self.current_player):
            moves.append(('move', pos))

        # Wall moves
        if self.players[self.current_player]['walls'] > 0:
            for x in range(8):
                for y in range(8):
                    if self.is_legal_wall(self.current_player, 'h', x, y):
                        moves.append(('wall', 'h', x, y))
                    if self.is_legal_wall(self.current_player, 'v', x, y):
                        moves.append(('wall', 'v', x, y))
        return moves

    def make_move(self, move):
        if move[0] == 'move':
            self.players[self.current_player]['pos'] = move[1]
            if move[1][1] == self.players[self.current_player]['goal_y']:
                self.winner = self.current_player
        elif move[0] == 'wall':
            wall_type, x, y = move[1], move[2], move[3]
            if wall_type == 'h':
                self.h_walls.add((x, y))
            else:
                self.v_walls.add((x, y))
            self.players[self.current_player]['walls'] -= 1

        self.current_player = 1 - self.current_player
