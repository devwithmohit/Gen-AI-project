import os
from src.preprocess import load_and_clean_text
from src.markov_model import build_transition_matrix
from src.generator import generate_sentence

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    file_path = os.path.join(BASE_DIR, "data", "alice.txt")
    tokens = load_and_clean_text(file_path)
    order = 4  # highest order = more coherent
    matrix = build_transition_matrix(tokens, order)
    print("\nGenerated Sentence:\n")
    print(generate_sentence(matrix, order, length=20))


if __name__ == "__main__":
    main()
