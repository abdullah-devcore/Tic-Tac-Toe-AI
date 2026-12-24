from minimax import AI, HUMAN, EMPTY, get_available_moves, check_winner


def alpha_beta(board, depth, alpha, beta, is_maximizing, stats):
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
            score = alpha_beta(board, depth + 1, alpha, beta, False, stats)
            board[move] = EMPTY

            if score > best_score:
                best_score = score
            if score > alpha:
                alpha = score
            if beta <= alpha:
                break

        return best_score

    else:
        best_score = 1000
        for move in get_available_moves(board):
            board[move] = HUMAN
            score = alpha_beta(board, depth + 1, alpha, beta, True, stats)
            board[move] = EMPTY

            if score < best_score:
                best_score = score
            if score < beta:
                beta = score
            if beta <= alpha:
                break

        return best_score


def get_best_move(board):
    if check_winner(board) is not None:
        return (None, 0, 0)

    stats = {"nodes": 1}
    best_move  = None
    best_score = -1000
    alpha      = -1000
    beta       = 1000

    for move in get_available_moves(board):
        board[move] = AI
        score = alpha_beta(board, 1, alpha, beta, False, stats)
        board[move] = EMPTY

        if score > best_score:
            best_score = score
            best_move  = move
        if score > alpha:
            alpha = score

    return (best_move, best_score, stats["nodes"])


if __name__ == "__main__":
    empty_board = [EMPTY] * 9

    move, score, nodes = get_best_move(empty_board)

    print(f"Best move : index {move} (row {move // 3}, col {move % 3})")
    print(f"Score     : {score}")
    print(f"Nodes     : {nodes}")
