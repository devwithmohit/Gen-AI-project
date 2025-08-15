from collections import defaultdict

def build_transition_matrix(tokens, order=1):
    matrix = defaultdict(list)  # Har key ke liye ek list of next words

    # Loop from start to (len(tokens) - order)
    for i in range(len(tokens) - order):
        
        # Current context (order words)
        key = tuple(tokens[i : i + order])
        
        # Next word in sequence
        next_word = tokens[i + order]
        
        # Add next_word to that context's list
        matrix[key].append(next_word)
    
    return matrix
