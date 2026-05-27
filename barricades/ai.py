import random
import collections

def get_shortest_path_dist(game, player_idx):
    start = game.players[player_idx]['pos']
    goal_y = game.players[player_idx]['goal_y']

    queue = collections.deque([(start, 0)])
    visited = {start}

    while queue:
        (curr_x, curr_y), dist = queue.popleft()
        if curr_y == goal_y:
            return dist

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = curr_x + dx, curr_y + dy
            if 0 <= nx < 9 and 0 <= ny < 9 and (nx, ny) not in visited:
                if not game.is_wall_between((curr_x, curr_y), (nx, ny)):
                    visited.add((nx, ny))
                    queue.append(((nx, ny), dist + 1))
    return 100 # No path (should not happen due to rules)

def evaluate_state(game):
    if game.winner == 0:
        return 1000
    if game.winner == 1:
        return -1000

    dist0 = get_shortest_path_dist(game, 0)
    dist1 = get_shortest_path_dist(game, 1)

    # Eval is from player 0 perspective
    return dist1 - dist0

def minimax(game, depth, alpha, beta, maximizing_player):
    if depth == 0 or game.winner is not None:
        return evaluate_state(game), None

    legal_moves = game.get_legal_moves()
    if not legal_moves:
        return evaluate_state(game), None

    # Sort moves: pawn moves first as they are often better/simpler to evaluate
    legal_moves.sort(key=lambda m: 0 if m[0] == 'move' else 1)

    best_move = None
    if maximizing_player:
        max_eval = -float('inf')
        for move in legal_moves:
            new_game = game.copy()
            new_game.make_move(move)
            eval_score, _ = minimax(new_game, depth - 1, alpha, beta, False)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = float('inf')
        for move in legal_moves:
            new_game = game.copy()
            new_game.make_move(move)
            eval_score, _ = minimax(new_game, depth - 1, alpha, beta, True)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move

class BarricadesAI:
    def __init__(self, player_idx, depth=2):
        self.player_idx = player_idx
        self.depth = depth

    def get_best_move(self, game):
        _, move = minimax(game, self.depth, -float('inf'), float('inf'), self.player_idx == 0)
        return move
