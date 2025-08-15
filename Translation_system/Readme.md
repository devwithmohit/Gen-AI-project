# Markov Text Generator 

# Markov Text Generator

A Python implementation of a text generator using Markov chains to create coherent-looking sentences based on input text.

## Project Overview

This project reads a text corpus (such as a book or article), builds a probabilistic model from it, and generates new sentences using Markov chain algorithms. The generator learns patterns from the input text and creates new content that follows similar linguistic structures.

## How It Works

### Markov Chain Concept
- A Markov Chain is a mathematical system where the next state depends only on the current state, not the entire history
- In text generation, the next word depends only on the current word(s), not the complete sentence history
- **Order 1**: Next word depends on the current word
- **Order 2**: Next word depends on the last two words

### Process Flow
1. **Input**: Read source text (alice.txt)
2. **Preprocessing**: Clean and tokenize the text
3. **Model Building**: Create Markov model with transition probabilities
4. **Generation**: Generate new sentences based on learned patterns
5. **Output**: Display generated text

## Project Structure

```
Project_01/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── main.py              # Main application entry point
│   ├── preprocess.py        # Text cleaning and tokenization
│   ├── markov_model.py      # Markov chain model implementation
│   └── generator.py         # Text generation logic
├── data/
│   └── alice.txt            # Source text corpus
├── concepts.txt             # Project documentation
├── requirements.txt         # Python dependencies
└── Readme.md               # This file
```

## Installation

1. Clone or download this project
2. Navigate to the project directory:
   ```bash
   cd Project_01
   ```
3. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the text generator:
```bash
python src/main.py
```

The program will:
- Load and preprocess the text from `data/alice.txt`
- Build a Markov model
- Generate and display new sentences

## Features

- Text preprocessing and tokenization
- Configurable Markov chain order
- Probabilistic text generation
- Clean, modular code structure

## Example Output

The generator creates sentences like:
```
"Alice was beginning to get very tired of sitting by her sister on the bank..."
```

## Requirements

See `requirements.txt` for specific Python package dependencies.

## Future Enhancements

- Support for different text file formats
- Adjustable sentence length
- Multiple model orders comparison
- Web interface