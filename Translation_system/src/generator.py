import random


def generate_sentence(matrix, order=1, length=15):
    start = random.choice(list(matrix.keys()))
    sentence = list(start)
    for _ in range(length - order):
        key = tuple(sentence[-order:])
        next_words = matrix.get(key, [])

        if not next_words:  # Agar list empty hai
            key = random.choice(list(matrix.keys()))  # Restart from random state
            next_words = matrix[key]

        next_word = random.choice(next_words)
        sentence.append(next_word)

    return " ".join(sentence)
