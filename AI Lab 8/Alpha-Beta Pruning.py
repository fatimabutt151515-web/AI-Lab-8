def minimax(node, alpha, beta, maximizingPlayer):

    if isinstance(node, int):
        return node

    if maximizingPlayer:

        bestValue = float('-inf')

        for child in node:

            value = minimax(child, alpha, beta, False)

            bestValue = max(bestValue, value)

            alpha = max(alpha, bestValue)

            if beta <= alpha:
                break

        return bestValue

    else:

        bestValue = float('inf')

        for child in node:

            value = minimax(child, alpha, beta, True)

            bestValue = min(bestValue, value)

            beta = min(beta, bestValue)

            if beta <= alpha:
                break

        return bestValue


# Game Tree
tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

# Calling Alpha-Beta Pruning
result = minimax(
    tree,
    float('-inf'),
    float('inf'),
    True
)

print("Alpha-Beta Result:", result)