AI    = "O"
HUMAN = "X"
EMPTY = " "

WINNING_COMBOS = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
]


def get_available_moves(board):
    return [i for i in range(9) if board[i] == EMPTY]


def check_winner(board):
    for combo in WINNING_COMBOS:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != EMPTY:
            return board[a]

    if EMPTY not in board:
        return "Draw"

    return None


def minimax(board, depth, is_maximizing, stats):
    stats["nodes"] += 1

    result = check_winner(board)
    if result == AI:
        return 10 - depth
    if result == HUMAN:
        return depth - 10
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -1000
        for move in get_available_moves(board):
            board[move] = AI
            score = minimax(board, depth + 1, False, stats)
            board[move] = EMPTY
            if score > best_score:
                best_score = score
        return best_score
    else:
        best_score = 1000
        for move in get_available_moves(board):
            board[move] = HUMAN
            score = minimax(board, depth + 1, True, stats)
            board[move] = EMPTY
            if score < best_score:
                best_score = score
        return best_score


def get_best_move(board):
    if check_winner(board) is not None:
        return (None, 0, 0)

    stats = {"nodes": 1}
    best_move  = None
    best_score = -1000

    for move in get_available_moves(board):
        board[move] = AI
        score = minimax(board, 1, False, stats)
        board[move] = EMPTY

        if score > best_score:
            best_score = score
            best_move  = move

    return (best_move, best_score, stats["nodes"])


if __name__ == "__main__":
    empty_board = [EMPTY] * 9

    move, score, nodes = get_best_move(empty_board)

    print(f"Best move : index {move} (row {move // 3}, col {move % 3})")
    print(f"Score     : {score}")
    print(f"Nodes     : {nodes}")
