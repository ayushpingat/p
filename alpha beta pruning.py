# Game Tree alpha beta pruning
tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]

def alpha_beta(node, alpha, beta, max_player):
    if isinstance(node, int):
        return node

    if max_player:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                print("Pruned at MAX:", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)

            if alpha >= beta:
                print("Pruned at MIN:", node[i+1:])
                break

        return value

print("Adversarial Search using Alpha-Beta Pruning")
print("\nGame Tree:", tree)

result = alpha_beta(tree, float('-inf'), float('inf'), True)

print("\nOptimal Value:", result)